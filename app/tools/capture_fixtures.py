#!/usr/bin/env python3
"""Capture real CoinGecko API responses as fixtures via the vault-backed helper.

Dev tool only (not needed to run the app). It shells out to the custom.coingecko
helper, which carries the API key through the Secure Vault surrogate exchange;
the key never appears in any file written here.

Usage: python3 tools/capture_fixtures.py
Writes fixtures/<slug>/*.json plus fixtures/<slug>/manifest.json, and shared
fixtures under fixtures/_shared/.
"""
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HELPER = str(Path.home() / "workspace/custom-connectors/custom.coingecko/bin/coingecko.py")
APP_DIR = Path(__file__).resolve().parent.parent
FIXTURES = APP_DIR / "fixtures"
NETWORK = "solana"

TOKENS = {
    "wsol": "So11111111111111111111111111111111111111112",
    # ANT: deep liquidity but both authorities active + Token-2022 permanent
    # delegate (chain-verified hard FAIL). FUNNY: CAUTION proof token.
    "ant": "ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe",
    "funny": "GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump",
    # STONK and WEIRDCAT addresses are read from the probe files if present,
    # else filled in below by the operator.
}
for slug, fname in (("stonk", "addr_stonk.txt"), ("weirdcat", "addr_weirdcat.txt")):
    p = Path("/tmp/cg-probe") / fname
    if p.exists() and p.read_text().strip():
        TOKENS[slug] = p.read_text().strip()

WALLET = "8AEVymZYxzhVKdzgMrnHuCdJ24f6n7huWRS7s6vDMyBJ"  # Superteam payout wallet (public)


def call(path, params=None):
    cmd = ["python3", HELPER, "get", path]
    for k, v in (params or {}).items():
        cmd.append(f"{k}={v}")
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    try:
        return json.loads(out.stdout)
    except json.JSONDecodeError:
        return {"status": -1, "data": {"error_body": (out.stdout + out.stderr)[:500]}}


def save(dest_dir, name, endpoint, params, result, manifest):
    dest_dir.mkdir(parents=True, exist_ok=True)
    entry = {
        "file": name,
        "endpoint": endpoint,
        "params": params or {},
        "status": result.get("status"),
        "captured_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    if result.get("status") == 200:
        (dest_dir / name).write_text(json.dumps(result["data"], indent=2))
    else:
        entry["error"] = json.dumps(result.get("data"))[:500]
    manifest.append(entry)
    print(f"  {name}: status {entry['status']}")


def pick_base_pool(pools_body, address):
    """Largest-reserve pool where the token is the base token, else None."""
    best = None
    for pool in pools_body.get("data", []):
        bt = pool.get("relationships", {}).get("base_token", {}).get("data", {}).get("id", "")
        if not bt.endswith(address):
            continue
        reserve = float(pool["attributes"].get("reserve_in_usd") or 0)
        if best is None or reserve > best[0]:
            best = (reserve, pool["attributes"]["address"])
    return best[1] if best else None


def main():
    for slug, address in TOKENS.items():
        print(f"== {slug} {address}")
        dest = FIXTURES / slug
        manifest = []
        jobs = [
            ("price.json", f"onchain/simple/networks/{NETWORK}/token_price/{address}",
             {"include_market_cap": "true", "include_24hr_vol": "true"}),
            ("info.json", f"onchain/networks/{NETWORK}/tokens/{address}/info", None),
            ("token.json", f"onchain/networks/{NETWORK}/tokens/{address}", {"include": "top_pools"}),
            ("holders.json", f"onchain/networks/{NETWORK}/tokens/{address}/top_holders", None),
            ("pools.json", f"onchain/networks/{NETWORK}/tokens/{address}/pools", {"page": "1"}),
        ]
        pools_body = None
        for name, endpoint, params in jobs:
            result = call(endpoint, params)
            save(dest, name, endpoint, params, result, manifest)
            if name == "pools.json" and result.get("status") == 200:
                pools_body = result["data"]
        pool_addr = pick_base_pool(pools_body, address) if pools_body else None
        if pool_addr:
            endpoint = f"onchain/networks/{NETWORK}/pools/{pool_addr}/ohlcv/day"
            params = {"aggregate": "1", "limit": "30"}
            save(dest, "ohlcv.json", endpoint, params, call(endpoint, params), manifest)
        else:
            manifest.append({"file": "ohlcv.json", "endpoint": None, "status": None,
                             "error": "no base-side pool found in pools.json page 1; OHLCV skipped"})
            print("  ohlcv.json: SKIPPED (no base-side pool)")
        (dest / "manifest.json").write_text(json.dumps(
            {"token_address": address, "network": NETWORK, "files": manifest}, indent=2))

    print("== _shared")
    dest = FIXTURES / "_shared"
    manifest = []
    save(dest, "megafilter.json", "onchain/pools/megafilter",
         {"networks": NETWORK, "checks": "good_gt_score", "sort": "h24_volume_usd_desc", "page": "1"},
         call("onchain/pools/megafilter",
              {"networks": NETWORK, "checks": "good_gt_score", "sort": "h24_volume_usd_desc", "page": "1"}),
         manifest)
    for name, ep in (("wallet_balances.json", f"onchain/wallets/{WALLET}/balances"),
                     ("wallet_pnl.json", f"onchain/wallets/{WALLET}/pnl")):
        save(dest, name, ep, {"networks": NETWORK}, call(ep, {"networks": NETWORK}), manifest)
    (dest / "manifest.json").write_text(json.dumps(
        {"wallet_address": WALLET, "network": NETWORK, "files": manifest}, indent=2))
    print("done")


if __name__ == "__main__":
    sys.exit(main())
