#!/usr/bin/env python3
"""Audit: prove every figure in a memo matches its fixture field.

This script re-extracts each figure directly from the raw fixture JSON with
its own code (it does not import app.fetch), then compares against the memo's
.facts.json sidecar and checks each displayed value appears in the memo text.

Usage: python3 -m app.audit <slug> <memo.md>
Exit code 0 = every figure traces to its source field.
"""
import base64
import json
import math
import struct
import sys
from datetime import datetime
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
FIXTURES = APP_DIR / "fixtures"


def fnum(v):
    if v is None:
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def attrs(body):
    return (body or {}).get("data", {}).get("attributes", {}) or {}


def expected_facts(slug):
    d = FIXTURES / slug
    manifest = json.loads((d / "manifest.json").read_text())
    addr = manifest["token_address"]
    as_of = datetime.fromisoformat(
        max(e["captured_at_utc"] for e in manifest["files"]).replace("Z", "+00:00"))
    price = attrs(json.loads((d / "price.json").read_text()))
    info = attrs(json.loads((d / "info.json").read_text()))
    token = attrs(json.loads((d / "token.json").read_text()))
    holders = attrs(json.loads((d / "holders.json").read_text())).get("holders") or []
    pools = json.loads((d / "pools.json").read_text()).get("data", [])
    ohlcv = attrs(json.loads((d / "ohlcv.json").read_text())).get("ohlcv_list") or []

    exp = {}
    p = fnum((price.get("token_prices") or {}).get(addr))
    exp["price_usd"] = p if p is not None else fnum(token.get("price_usd"))
    exp["market_cap_usd"] = fnum(token.get("market_cap_usd"))
    exp["fdv_usd"] = fnum(token.get("fdv_usd"))

    base = [p for p in pools
            if p["relationships"]["base_token"]["data"]["id"].endswith(addr)]
    pool = max(base, key=lambda p: fnum(p["attributes"].get("reserve_in_usd")) or 0) if base else None
    pa = pool["attributes"] if pool else {}
    exp["base_pool"] = pa.get("name")
    exp["liquidity_usd"] = fnum(pa.get("reserve_in_usd"))
    exp["volume_h24_usd"] = fnum((pa.get("volume_usd") or {}).get("h24"))
    exp["price_change_h24_pct"] = fnum((pa.get("price_change_percentage") or {}).get("h24"))
    if pa.get("pool_created_at"):
        created = datetime.fromisoformat(pa["pool_created_at"].replace("Z", "+00:00"))
        exp["pool_age_days"] = (as_of - created).total_seconds() / 86400.0
    else:
        exp["pool_age_days"] = None

    exp["gt_score"] = fnum(info.get("gt_score"))
    exp["gt_verified"] = info.get("gt_verified")
    exp["mint_authority"] = info.get("mint_authority")
    exp["freeze_authority"] = info.get("freeze_authority")
    hi = info.get("holders") or {}
    exp["holder_count"] = hi.get("count")
    exp["top10_share_pct"] = fnum((hi.get("distribution_percentage") or {}).get("top_10"))

    non_lp = [h for h in holders if (h.get("label") or "").upper() != "LP"]
    exp["largest_non_lp_holder_pct"] = fnum(non_lp[0].get("percentage")) if non_lp else None
    exp["lp_holder_share_pct"] = (
        sum(fnum(h.get("percentage")) or 0.0 for h in holders
            if (h.get("label") or "").upper() == "LP") if holders else None)
    exp["developer_holding_pct"] = fnum(info.get("developer_holding_percentage"))

    exp["ohlcv_days"] = len(ohlcv) or None
    ranges = [(r[2] - r[3]) / r[4] * 100.0 for r in ohlcv if r[4]]
    exp["max_daily_range_pct"] = max(ranges) if ranges else None
    vols = [r[5] for r in ohlcv]
    if len(vols) >= 4 and sum(vols[3:]):
        exp["volume_trend_ratio"] = (sum(vols[:3]) / 3.0) / (sum(vols[3:]) / len(vols[3:]))
    else:
        exp["volume_trend_ratio"] = None
    exp["volume_to_liquidity"] = (
        exp["volume_h24_usd"] / exp["liquidity_usd"]
        if exp["volume_h24_usd"] is not None and exp["liquidity_usd"] else None)

    # Exit-impact model, re-derived independently: impact = X/(reserve/2 + X).
    reserve = exp["liquidity_usd"]
    for exit_usd in (100, 500, 1000):
        exp[f"exit_impact_{exit_usd}_pct"] = (
            exit_usd / (reserve / 2.0 + exit_usd) * 100.0 if reserve else None)
    exp["max_safe_exit_usd"] = (0.02 / 0.98) * (reserve / 2.0) if reserve else None

    exp.update(expected_chain_facts(slug, manifest))
    return exp


def expected_chain_facts(slug, manifest):
    """Re-derive chain figures from chain_*.json fixtures with audit-local code."""
    d = FIXTURES / slug
    entries = {e["rpc_method"]: e for e in manifest["files"] if e.get("rpc_method")}
    exp = {}
    chain_keys = ["chain_program", "chain_mint_authority", "chain_freeze_authority",
                  "chain_decimals", "chain_supply_ui", "chain_permanent_delegate",
                  "chain_transfer_hook", "chain_transfer_fee_bps",
                  "chain_default_account_state", "chain_pausable", "chain_extensions",
                  "chain_largest_holder_pct", "chain_top10_holder_pct",
                  "chain_holder_accounts", "chain_holders_method"]
    acct_entry = entries.get("getAccountInfo")
    if not acct_entry or acct_entry.get("status") != 200:
        exp["chain_check_status"] = "unavailable"
        for k in chain_keys:
            exp[k] = None
        return exp
    payload = json.loads((d / acct_entry["file"]).read_text())
    value = payload["result"]["value"]
    info = value["data"]["parsed"]["info"]
    exp["chain_program"] = ("Token-2022" if value["owner"] ==
                            "TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb" else "SPL Token")
    exp["chain_mint_authority"] = info.get("mintAuthority") or "renounced"
    exp["chain_freeze_authority"] = info.get("freezeAuthority") or "renounced"
    exp["chain_decimals"] = info.get("decimals")
    supply_raw = info.get("supply")
    exp["chain_supply_ui"] = (int(supply_raw) / (10 ** int(info["decimals"]))
                              if supply_raw is not None else None)
    ext = {e["extension"]: (e.get("state") or {}) for e in info.get("extensions") or []}
    exp["chain_extensions"] = sorted(ext.keys())
    exp["chain_permanent_delegate"] = (ext.get("permanentDelegate") or {}).get("delegate") or "none"
    hook = ext.get("transferHook")
    if hook is None:
        exp["chain_transfer_hook"] = "absent"
    elif hook.get("programId"):
        exp["chain_transfer_hook"] = hook["programId"]
    else:
        exp["chain_transfer_hook"] = "present-inert"
    newer = (ext.get("transferFeeConfig") or {}).get("newerTransferFee") or {}
    exp["chain_transfer_fee_bps"] = (int(newer["transferFeeBasisPoints"])
                                     if newer.get("transferFeeBasisPoints") is not None else None)
    exp["chain_default_account_state"] = (
        (ext.get("defaultAccountState") or {}).get("accountState") or "absent")
    exp["chain_pausable"] = "pausableConfig" in ext

    amounts = None
    method = None
    largest_entry = entries.get("getTokenLargestAccounts")
    accounts_entry = entries.get("getProgramAccounts")
    if largest_entry and largest_entry.get("status") == 200:
        vals = json.loads((d / largest_entry["file"]).read_text())["result"]["value"]
        amounts = [int(v["amount"]) for v in vals]
        method = "getTokenLargestAccounts"
    elif accounts_entry and accounts_entry.get("status") == 200:
        vals = json.loads((d / accounts_entry["file"]).read_text()).get("result") or []
        amounts = []
        for v in vals:
            raw = base64.b64decode(v["account"]["data"][0])
            amounts.append(struct.unpack("<Q", raw[:8])[0])
        method = "getProgramAccounts"
    if amounts is None:
        exp["chain_check_status"] = "partial"
        exp["chain_largest_holder_pct"] = None
        exp["chain_top10_holder_pct"] = None
        exp["chain_holder_accounts"] = None
        exp["chain_holders_method"] = None
    else:
        exp["chain_check_status"] = "ok"
        total = int(supply_raw) if supply_raw is not None else None
        ordered = sorted(amounts, reverse=True)
        exp["chain_largest_holder_pct"] = (ordered[0] / total * 100.0
                                           if ordered and total else None)
        exp["chain_top10_holder_pct"] = (sum(ordered[:10]) / total * 100.0
                                         if ordered and total else None)
        exp["chain_holder_accounts"] = sum(1 for a in amounts if a > 0)
        exp["chain_holders_method"] = method
    return exp


def expected_wallet_facts(slug, sidecar):
    """Re-derive wallet figures from the shared wallet fixtures, audit-local."""
    wallet = sidecar.get("wallet_address")
    if not wallet or not sidecar.get("wallet_facts"):
        return {}
    shared = FIXTURES / "_shared"
    manifest = json.loads((shared / "manifest.json").read_text())
    by_ep = {e["endpoint"]: e["file"] for e in manifest["files"]
             if e.get("endpoint") and e.get("status") == 200}
    bal_ep = f"onchain/wallets/{wallet}/balances"
    pnl_ep = f"onchain/wallets/{wallet}/pnl"
    if bal_ep not in by_ep or pnl_ep not in by_ep:
        return {}
    bal = attrs(json.loads((shared / by_ep[bal_ep]).read_text()))
    pnl = attrs(json.loads((shared / by_ep[pnl_ep]).read_text()))
    token_addr = sidecar.get("token_address")
    exp = {}
    total = fnum(bal.get("total_value_usd"))
    exp["wallet_total_value_usd"] = total
    exp["wallet_holdings_count"] = bal.get("total_holdings")
    exp["wallet_realized_pnl_usd"] = fnum(pnl.get("total_realized_pnl_usd"))
    exp["wallet_unrealized_pnl_usd"] = fnum(pnl.get("total_unrealized_pnl_usd"))
    entry = next((b for b in bal.get("balances") or []
                  if b.get("address") == token_addr), None)
    balance = fnum(entry.get("balance")) if entry else 0.0
    exp["wallet_token_balance"] = balance
    api_value = fnum(entry.get("value_usd")) if entry else None
    if api_value is not None:
        value = api_value
    elif balance:
        price = attrs(json.loads((FIXTURES / slug / "price.json").read_text()))
        p = fnum((price.get("token_prices") or {}).get(token_addr))
        value = balance * p if p else None
    else:
        value = None
    exp["wallet_token_value_usd"] = value
    exp["wallet_exposure_usd"] = value
    exp["wallet_exposure_pct"] = (value / (total + value) * 100.0
                                  if (total is not None and value is not None
                                      and (total + value)) else None)
    stats = next((t for t in pnl.get("token_stats") or []
                  if t.get("address") == token_addr), None)
    exp["wallet_token_realized_pnl_usd"] = fnum(stats.get("realized_pnl_usd")) if stats else None
    exp["wallet_token_unrealized_pnl_usd"] = fnum(stats.get("unrealized_pnl_usd")) if stats else None
    return exp


def close(a, b):
    if a is None or b is None:
        return a is None and b is None
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-12)
    return a == b


def audit(slug, memo_path):
    memo_path = Path(memo_path)
    sidecar = json.loads(memo_path.with_suffix(".facts.json").read_text())
    memo_text = memo_path.read_text()
    exp = expected_facts(slug)
    failures = []
    checked = 0
    for fact in sidecar["facts"]:
        key = fact["key"]
        if key not in exp:
            failures.append(f"{key}: no independent expectation (unknown fact key)")
            continue
        checked += 1
        if not close(fact["raw"], exp[key]):
            failures.append(f"{key}: memo raw {fact['raw']!r} != fixture value {exp[key]!r}")
        if fact["display"] not in memo_text:
            failures.append(f"{key}: display {fact['display']!r} not found in memo text")
    wexp = expected_wallet_facts(slug, sidecar)
    for fact in sidecar.get("wallet_facts", []):
        key = fact["key"]
        if key not in wexp:
            failures.append(f"{key}: no independent wallet expectation (unknown fact key)")
            continue
        checked += 1
        if not close(fact["raw"], wexp[key]):
            failures.append(f"{key}: memo raw {fact['raw']!r} != fixture value {wexp[key]!r}")
        if fact["display"] not in memo_text:
            failures.append(f"{key}: display {fact['display']!r} not found in memo text")
    if sidecar.get("wallet_facts"):
        exp_f = next((f for f in sidecar["wallet_facts"]
                      if f["key"] == "wallet_exposure_usd"), None)
        if exp_f and exp_f["raw"]:
            checked += 1
            if exp_f["display"] not in memo_text:
                failures.append("wallet exposure line missing from memo text")
    # Comparables trace to the shared megafilter fixture, with the same
    # screen the fetch layer applies, re-derived here independently:
    # under-7-days exclusion, dedupe by base token (largest pool kept),
    # SOL/USDC/USDT majors excluded unless the gated token is one.
    mega = json.loads((FIXTURES / "_shared" / "megafilter.json").read_text()).get("data", [])
    manifest = json.loads((FIXTURES / slug / "manifest.json").read_text())
    as_of = datetime.fromisoformat(
        max(e["captured_at_utc"] for e in manifest["files"]).replace("Z", "+00:00"))
    gated = sidecar.get("token_address") or ""
    majors = {"So11111111111111111111111111111111111111112",
              "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
              "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB"}
    best = {}
    for p in mega:
        created_raw = p["attributes"].get("pool_created_at")
        if created_raw:
            created = datetime.fromisoformat(created_raw.replace("Z", "+00:00"))
            if (as_of - created).total_seconds() < 7 * 86400:
                continue
        base_id = (((p.get("relationships") or {}).get("base_token") or {})
                   .get("data") or {}).get("id") or ""
        base_token = base_id.split("_", 1)[1] if "_" in base_id else base_id
        if base_token in majors and gated not in majors:
            continue
        key = base_token or p["attributes"].get("address")
        prev = best.get(key)
        if prev is None or (fnum(p["attributes"].get("reserve_in_usd")) or 0) > \
                (fnum(prev["attributes"].get("reserve_in_usd")) or 0):
            best[key] = p
    screened = sorted(
        best.values(),
        key=lambda p: fnum((p["attributes"].get("volume_usd") or {}).get("h24")) or 0,
        reverse=True)[:5]
    if len(sidecar.get("comparables", [])) != len(screened):
        failures.append(
            f"comparables: memo has {len(sidecar.get('comparables', []))}, "
            f"independent screen yields {len(screened)}")
    for i, comp in enumerate(sidecar.get("comparables", [])):
        a = screened[i]["attributes"]
        if comp.get("address") != a.get("address"):
            failures.append(f"comparables[{i}]: address {comp.get('address')!r} != fixture {a.get('address')!r}")
        pairs = [("reserve_in_usd", fnum(a.get("reserve_in_usd"))),
                 ("volume_h24_usd", fnum((a.get("volume_usd") or {}).get("h24"))),
                 ("price_change_h24_pct", fnum((a.get("price_change_percentage") or {}).get("h24")))]
        checked += 1
        if comp["name"] != a.get("name"):
            failures.append(f"comparables[{i}]: name {comp['name']!r} != fixture {a.get('name')!r}")
        for k, v in pairs:
            if not close(comp[k], v):
                failures.append(f"comparables[{i}].{k}: {comp[k]!r} != fixture {v!r}")
    # Score arithmetic.
    total = sum(c["points"] for c in sidecar["components"])
    checked += 1
    if total != sidecar["score"]:
        failures.append(f"score: components sum {total} != sidecar score {sidecar['score']}")
    expected_verdict = "FAIL" if sidecar["hard_fails"] else (
        "PASS" if total >= 70 else "CAUTION" if total >= 45 else "FAIL")
    # Verdict caps, recomputed from independently derived figures.
    cap_applies = False
    if expected_verdict == "PASS":
        impact500 = exp.get("exit_impact_500_pct")
        if impact500 is not None and impact500 > 15:
            expected_verdict = "CAUTION"
            cap_applies = True
        fee_bps = exp.get("chain_transfer_fee_bps")
        if fee_bps and fee_bps >= 1000:
            expected_verdict = "CAUTION"
            cap_applies = True
    if expected_verdict != sidecar["verdict"]:
        failures.append(f"verdict: {sidecar['verdict']} != rubric outcome {expected_verdict}")
    if cap_applies and not sidecar.get("caps"):
        failures.append("caps: cap condition holds but sidecar records no cap")
    for cap in sidecar.get("caps", []):
        checked += 1
        if cap not in memo_text:
            failures.append("caps: cap text missing from memo")
    if f"VERDICT: {sidecar['verdict']}" not in memo_text:
        failures.append("verdict line missing from memo text")
    return checked, failures


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    checked, failures = audit(argv[1], argv[2])
    print(f"audited {checked} figures for {argv[1]}")
    if failures:
        for f in failures:
            print(f"FAIL {f}")
        return 1
    print("AUDIT PASS: every figure matches its fixture field")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
