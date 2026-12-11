#!/usr/bin/env python3
"""Batch scan mode: run the pre-entry gate over many tokens at once.

This is the "acts on its own" surface: one command scans a cohort (current
Solana trending pools, or every captured fixture) and emits a verdict table
— token, score, verdict, top risk — plus pass/caution/fail counts. The same
table feeds the proof-pack cohort analysis.

Usage (from the coingecko-agent/ folder):
  python3 -m app.batch [--fixtures] [--limit 20] [--out file]
  python3 -m app.batch --capture 10 [--out file]

Modes:
  live (default)  trending pools via the CoinGecko API (COINGECKO_API_KEY),
                  each token gated live (CoinGecko + Solana RPC).
  --fixtures      scan every captured fixture slug offline, no key needed.
  --capture N     dev mode: capture CG + chain fixtures for the top N
                  trending base tokens via the vault-backed helper, then
                  scan them. Builds the proof-pack cohort.
"""
import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from .client import (CoinGeckoError, GateInputError, LiveClient, FIXTURES_DIR,
                     fixture_slug_for)
from .memo import run

HELPER = str(Path.home() / "workspace/custom-connectors/custom.coingecko/bin/coingecko.py")
NETWORK = "solana"


def _base_address(pool):
    bt = pool.get("relationships", {}).get("base_token", {}).get("data", {}).get("id", "")
    return bt.rsplit("_", 1)[-1] if "_" in bt else bt


def _top_risk(sidecar):
    if sidecar["hard_fails"]:
        return sidecar["hard_fails"][0]
    if sidecar.get("caps"):
        return sidecar["caps"][0]
    if sidecar["risks"]:
        return sidecar["risks"][0]
    return "—"


def scan(addresses, fixtures):
    rows = []
    for addr in addresses:
        try:
            _memo, sidecar = run(addr, fixtures=fixtures)
            rows.append({
                "token": f"{sidecar['name']} ({sidecar['symbol']})",
                "address": addr,
                "score": sidecar["score"],
                "verdict": sidecar["verdict"],
                "top_risk": _top_risk(sidecar),
                "chain_status": sidecar.get("chain", {}).get("status"),
            })
        except Exception as e:
            rows.append({"token": addr[:12] + "…", "address": addr, "score": None,
                         "verdict": "ERROR", "top_risk": str(e)[:160],
                         "chain_status": None})
    return rows


def render(rows, title):
    counts = {"PASS": 0, "CAUTION": 0, "FAIL": 0, "ERROR": 0}
    for r in rows:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    lines = [f"# {title}", "",
             f"Scanned {len(rows)} tokens: {counts['PASS']} PASS · "
             f"{counts['CAUTION']} CAUTION · {counts['FAIL']} FAIL"
             + (f" · {counts['ERROR']} ERROR" if counts["ERROR"] else ""),
             "",
             "| Token | Score | Verdict | Top risk |",
             "|---|---|---|---|"]
    for r in rows:
        score = "—" if r["score"] is None else f"{r['score']}/100"
        risk = r["top_risk"].replace("|", "\\|")
        lines.append(f"| {r['token']} | {score} | {r['verdict']} | {risk} |")
    lines += ["",
              "Gate: verdict-first rubric (RUBRIC.md), CoinGecko API + Solana RPC "
              "chain verification. Scores and verdicts are computed by this gate, "
              "not CoinGecko fields. Not financial advice."]
    return "\n".join(lines) + "\n", counts


def trending_addresses(client, limit):
    body = client.get(f"onchain/networks/{NETWORK}/trending_pools")
    seen, out = set(), []
    for pool in body.get("data", []):
        addr = _base_address(pool)
        if addr and addr not in seen:
            seen.add(addr)
            out.append(addr)
        if len(out) >= limit:
            break
    return out


def fixture_addresses(limit):
    out = []
    for child in sorted(FIXTURES_DIR.iterdir()):
        if child.name.startswith("_"):
            continue
        manifest = child / "manifest.json"
        if manifest.exists():
            out.append(json.loads(manifest.read_text())["token_address"])
        if len(out) >= limit:
            break
    return out


def _helper_call(path, params=None):
    cmd = ["python3", HELPER, "get", path]
    for k, v in (params or {}).items():
        cmd.append(f"{k}={v}")
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    try:
        return json.loads(out.stdout)
    except json.JSONDecodeError:
        return {"status": -1, "data": {"error_body": (out.stdout + out.stderr)[:300]}}


def capture_cohort(limit):
    """Capture CG + chain fixtures for the top trending base tokens."""
    from .tools.capture_chain import capture_for
    trending = _helper_call(f"onchain/networks/{NETWORK}/trending_pools")
    if trending.get("status") != 200:
        raise CoinGeckoError(trending.get("status", 0), "trending_pools capture failed")
    pools = trending["data"].get("data", [])
    captured = []
    seen = set()
    for pool in pools:
        addr = _base_address(pool)
        if not addr or addr in seen:
            continue
        seen.add(addr)
        name = pool.get("attributes", {}).get("name") or addr[:6]
        symbol = name.split("/")[0].strip()
        slug = re.sub(r"[^a-z0-9]+", "", symbol.lower()) or addr[:6].lower()
        existing = fixture_slug_for(addr)
        if existing:
            slug = existing
        else:
            base_slug, n = slug, 2
            while (FIXTURES_DIR / slug / "manifest.json").exists():
                slug = f"{base_slug}{n}"
                n += 1
        dest = FIXTURES_DIR / slug
        dest.mkdir(parents=True, exist_ok=True)
        manifest_path = dest / "manifest.json"
        kept = []
        if manifest_path.exists():
            kept = [e for e in json.loads(manifest_path.read_text())["files"]
                    if e.get("rpc_method")]
        entries = []
        jobs = [
            ("price.json", f"onchain/simple/networks/{NETWORK}/token_price/{addr}",
             {"include_market_cap": "true", "include_24hr_vol": "true"}),
            ("info.json", f"onchain/networks/{NETWORK}/tokens/{addr}/info", None),
            ("token.json", f"onchain/networks/{NETWORK}/tokens/{addr}", {"include": "top_pools"}),
            ("holders.json", f"onchain/networks/{NETWORK}/tokens/{addr}/top_holders", None),
            ("pools.json", f"onchain/networks/{NETWORK}/tokens/{addr}/pools", {"page": "1"}),
        ]
        pools_body = None
        for fname, endpoint, params in jobs:
            result = _helper_call(endpoint, params)
            entry = {"file": fname, "endpoint": endpoint, "params": params or {},
                     "status": result.get("status"),
                     "captured_at_utc": datetime.now(timezone.utc).isoformat()}
            if result.get("status") == 200:
                (dest / fname).write_text(json.dumps(result["data"], indent=2))
                if fname == "pools.json":
                    pools_body = result["data"]
            else:
                entry["error"] = json.dumps(result.get("data"))[:300]
            entries.append(entry)
        pool_addr = None
        best = -1.0
        for p in (pools_body or {}).get("data", []):
            if _base_address(p) != addr:
                continue
            reserve = float(p["attributes"].get("reserve_in_usd") or 0)
            if reserve > best:
                best, pool_addr = reserve, p["attributes"]["address"]
        if pool_addr:
            endpoint = f"onchain/networks/{NETWORK}/pools/{pool_addr}/ohlcv/day"
            params = {"aggregate": "1", "limit": "30"}
            result = _helper_call(endpoint, params)
            entry = {"file": "ohlcv.json", "endpoint": endpoint, "params": params,
                     "status": result.get("status"),
                     "captured_at_utc": datetime.now(timezone.utc).isoformat()}
            if result.get("status") == 200:
                (dest / "ohlcv.json").write_text(json.dumps(result["data"], indent=2))
            else:
                entry["error"] = json.dumps(result.get("data"))[:300]
            entries.append(entry)
        manifest_path.write_text(json.dumps(
            {"token_address": addr, "network": NETWORK, "files": entries + kept}, indent=2))
        capture_for(slug, addr)
        captured.append(addr)
        print(f"captured {slug} {addr}")
        if len(captured) >= limit:
            break
    return captured


def main(argv=None):
    parser = argparse.ArgumentParser(description="Batch pre-entry gate scan")
    parser.add_argument("--fixtures", action="store_true",
                        help="scan captured fixture slugs offline")
    parser.add_argument("--capture", type=int, default=None, metavar="N",
                        help="capture fixtures for top N trending tokens, then scan")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--out", default=None, help="write table to this file")
    args = parser.parse_args(argv)
    if args.limit < 1:
        parser.error("--limit must be at least 1")
    if args.capture is not None and args.capture < 1:
        parser.error("--capture must be at least 1")
    try:
        if args.capture:
            addresses = capture_cohort(args.capture)
            rows = scan(addresses, fixtures=True)
            title = f"Batch gate scan — trending cohort ({len(addresses)} tokens, captured fixtures)"
        elif args.fixtures:
            addresses = fixture_addresses(args.limit)
            rows = scan(addresses, fixtures=True)
            title = f"Batch gate scan — fixture cohort ({len(addresses)} tokens)"
        else:
            client = LiveClient()
            addresses = trending_addresses(client, args.limit)
            rows = scan(addresses, fixtures=False)
            title = f"Batch gate scan — live trending pools ({len(addresses)} tokens)"
    except (CoinGeckoError, GateInputError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    text, counts = render(rows, title)
    if args.out:
        out = Path(args.out)
        try:
            out.write_text(text)
            out.with_suffix(".json").write_text(json.dumps(
                {"title": title, "counts": counts, "rows": rows}, indent=2))
        except OSError as e:
            print(f"error: could not write {out} ({e.strerror or e}) — "
                  "check the path and try again.", file=sys.stderr)
            return 1
        print(f"wrote {out} ({counts})")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
