#!/usr/bin/env python3
"""Proof-pack cohort capture (Dec 11): freeze selection, gate, write cohort.

Selection is frozen BEFORE any gating: base-token addresses in API returned
order from Solana new_pools (up to 20) then trending_pools (up to 10),
deduped across both surfaces (first occurrence wins, surface recorded);
if one surface yields fewer unique tokens, the shortfall is filled from the
other surface in order. Once frozen, no token is added, removed, or swapped
for any reason — gate ERROR rows stay in the cohort.

Gating runs the real per-token memo path (app.memo.run) with the CoinGecko
calls carried by the vault-backed helper (the API key never appears here),
plus the live Solana RPC chain layer. Cohort baselines come from each
token's memo sidecar facts: capture_liquidity_usd = fact liquidity_usd
(main-pool reserve — largest pool with the token as base, the exact
definition score_cohort.py re-fetches on Dec 15) and capture_price_usd =
fact price_usd. Null facts stay null.

Outputs:
  proofpack/cohort_2026-12-11.json
  proofpack/raw_2026-12-11/  (surface responses, frozen selection,
                               per-token memos, sidecars, raw API calls)
"""
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROOFPACK = ROOT / "proofpack"
RAW = PROOFPACK / "raw_2026-12-11"
HELPER = str(Path.home() / "workspace/custom-connectors/custom.coingecko/bin/coingecko.py")
NETWORK = "solana"
TARGET_TOTAL = 30
NEW_QUOTA = 20
TRENDING_QUOTA = 10

sys.path.insert(0, str(ROOT))
from app import memo as memo_mod  # noqa: E402
from app.client import CoinGeckoError  # noqa: E402


def helper_call(path, params=None, timeout=90):
    cmd = ["python3", HELPER, "get", path]
    for k, v in (params or {}).items():
        cmd.append(f"{k}={v}")
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return json.loads(out.stdout)
    except Exception as e:
        return {"status": -1, "data": {"error_body": f"{type(e).__name__}: {e}"[:300]}}


def base_address(pool):
    bt = pool.get("relationships", {}).get("base_token", {}).get("data", {}).get("id", "")
    return bt.rsplit("_", 1)[-1] if "_" in bt else bt


def surface_tokens(surface):
    """Ordered (address, pool_name) pairs from a pools surface, page 1 then
    page 2 only if page 1 yields fewer than TARGET_TOTAL unique tokens."""
    pairs, seen = [], set()
    pages_fetched = []
    for page in ("1", "2"):
        result = helper_call(f"onchain/networks/{NETWORK}/{surface}", {"page": page})
        RAW.mkdir(parents=True, exist_ok=True)
        (RAW / f"{surface}_page{page}.json").write_text(json.dumps(result, indent=2))
        pages_fetched.append({"surface": surface, "page": page, "status": result.get("status")})
        if result.get("status") != 200:
            print(f"{surface} page {page}: status {result.get('status')}")
            break
        pools = result["data"].get("data", [])
        for pool in pools:
            addr = base_address(pool)
            if addr and addr not in seen:
                seen.add(addr)
                pairs.append((addr, pool.get("attributes", {}).get("name") or ""))
        print(f"{surface} page {page}: {len(pools)} pools, {len(pairs)} unique base tokens so far")
        if len(pairs) >= TARGET_TOTAL:
            break
    return pairs, pages_fetched


def freeze_selection():
    new_pairs, new_pages = surface_tokens("new_pools")
    trend_pairs, trend_pages = surface_tokens("trending_pools")
    new_addrs = [a for a, _ in new_pairs]
    trend_addrs = [a for a, _ in trend_pairs]
    name_by_addr = {}
    for addr, name in new_pairs + trend_pairs:
        name_by_addr.setdefault(addr, name)

    selected, seen = [], set()

    def take(addrs, surface, quota):
        n = 0
        for addr in addrs:
            if n >= quota:
                break
            if addr in seen:
                continue
            seen.add(addr)
            selected.append({"address": addr, "surface": surface,
                             "listing_pool_name": name_by_addr.get(addr, "")})
            n += 1
        return n

    n_new = take(new_addrs, "new_pools", NEW_QUOTA)
    n_trend = take(trend_addrs, "trending_pools", TRENDING_QUOTA)
    # Fill any shortfall from the other surface, in order.
    if len(selected) < TARGET_TOTAL:
        n_new += take(new_addrs, "new_pools", TARGET_TOTAL - len(selected))
    if len(selected) < TARGET_TOTAL:
        n_trend += take(trend_addrs, "trending_pools", TARGET_TOTAL - len(selected))

    frozen_at = datetime.now(timezone.utc).isoformat()
    frozen = {
        "frozen_at_utc": frozen_at,
        "selection_rule": ("Base-token addresses in API returned order from Solana "
                           "new_pools (up to 20) then trending_pools (up to 10), deduped "
                           "across both surfaces with first occurrence winning and the "
                           "surface recorded; if one surface yielded fewer unique tokens, "
                           "the shortfall was filled from the other surface in order, and "
                           "the frozen list was never changed after selection."),
        "counts": {"new_pools": n_new, "trending_pools": n_trend, "total": len(selected)},
        "pages_fetched": new_pages + trend_pages,
        "tokens": selected,
    }
    (RAW / "frozen_selection.json").write_text(json.dumps(frozen, indent=2))
    print(f"FROZEN: {len(selected)} tokens ({n_new} new_pools + {n_trend} trending_pools) at {frozen_at}")
    return frozen


class HelperClient:
    """LiveClient stand-in: same .get contract, calls via the vault helper.
    Logs every raw response for the token being gated. The megafilter
    comparables response is cached within the run (it does not affect
    verdicts; every other endpoint is fetched fresh per token)."""

    _mega_cache = None

    def __init__(self):
        self.calls = []

    def get(self, path, params=None):
        path = path.lstrip("/")
        if path == "onchain/pools/megafilter" and HelperClient._mega_cache is not None:
            return HelperClient._mega_cache
        result = helper_call(path, params)
        self.calls.append({"path": path, "params": params or {},
                           "status": result.get("status"), "data": result.get("data")})
        if result.get("status") != 200:
            body = json.dumps(result.get("data"))[:300]
            raise CoinGeckoError(result.get("status") or 0, body)
        if path == "onchain/pools/megafilter":
            HelperClient._mega_cache = result["data"]
        return result["data"]


def top_risk(sidecar):
    if sidecar.get("hard_fails"):
        return sidecar["hard_fails"][0]
    if sidecar.get("caps"):
        return sidecar["caps"][0]
    if sidecar.get("risks"):
        return sidecar["risks"][0]
    return "—"


def listing_label(pool_name, addr):
    sym = (pool_name or "").split("/")[0].strip() or addr[:6]
    return sym, sym


def gate_token(entry):
    addr = entry["address"]
    client = HelperClient()
    memo_mod.LiveClient = lambda: client  # app.memo.run builds its client here
    attempted_at = datetime.now(timezone.utc).isoformat()
    try:
        memo_text, sidecar = memo_mod.run(addr, fixtures=False)
    except Exception as e:
        (RAW / f"{addr}.api.json").write_text(json.dumps(
            {"address": addr, "attempted_at_utc": attempted_at, "calls": client.calls}, indent=2))
        name, symbol = listing_label(entry.get("listing_pool_name"), addr)
        print(f"ERROR {addr[:8]}… {e}")
        return {"address": addr, "name": name, "symbol": symbol, "verdict": "ERROR",
                "score": None, "top_risk": f"{type(e).__name__}: {e}"[:300],
                "surface": entry["surface"], "captured_at": attempted_at,
                "capture_liquidity_usd": None, "capture_price_usd": None}
    (RAW / f"{addr}.md").write_text(memo_text)
    (RAW / f"{addr}.facts.json").write_text(json.dumps(sidecar, indent=2))
    (RAW / f"{addr}.api.json").write_text(json.dumps(
        {"address": addr, "attempted_at_utc": attempted_at, "calls": client.calls}, indent=2))
    facts = {f["key"]: f.get("raw") for f in sidecar.get("facts", [])}
    name = sidecar.get("name")
    symbol = sidecar.get("symbol")
    if not name or name == "unknown" or not symbol or symbol == "?":
        lname, lsym = listing_label(entry.get("listing_pool_name"), addr)
        name = name if name and name != "unknown" else lname
        symbol = symbol if symbol and symbol != "?" else lsym
    row = {"address": addr, "name": name, "symbol": symbol,
           "verdict": sidecar["verdict"], "score": sidecar["score"],
           "top_risk": top_risk(sidecar), "surface": entry["surface"],
           "captured_at": sidecar.get("as_of") or attempted_at,
           "capture_liquidity_usd": facts.get("liquidity_usd"),
           "capture_price_usd": facts.get("price_usd")}
    print(f"{row['verdict']:7s} {row['score']:>3}/100 {symbol} liq={row['capture_liquidity_usd']} price={row['capture_price_usd']}")
    return row


def main():
    frozen = freeze_selection()
    rows = []
    for i, entry in enumerate(frozen["tokens"], 1):
        print(f"[{i}/{len(frozen['tokens'])}] {entry['address']} ({entry['surface']})")
        rows.append(gate_token(entry))
        time.sleep(0.3)
    cohort = {
        "capture_date": "Dec 11",
        "captured_at_utc": frozen["frozen_at_utc"],
        "selection_rule": frozen["selection_rule"],
        "selection_counts": frozen["counts"],
        "rows": rows,
    }
    out = PROOFPACK / "cohort_2026-12-11.json"
    out.write_text(json.dumps(cohort, indent=2))
    counts = {}
    for r in rows:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    print(f"wrote {out}: {len(rows)} rows, verdicts {counts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
