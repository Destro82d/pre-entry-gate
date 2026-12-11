#!/usr/bin/env python3
"""Capture real Solana RPC responses as chain fixtures (public RPC, no key).

Writes fixtures/<slug>/chain_account.json (getAccountInfo),
chain_largest.json (getTokenLargestAccounts) and, only when the largest
call is unavailable, chain_accounts.json (getProgramAccounts fallback).
Manifest entries carry an "rpc_method" key; failed captures are recorded
with their error so fixture mode reports the same unavailability honestly.

Usage: python3 tools/capture_chain.py [slug ...]   (default: all slugs)
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP_DIR.parent))
from app.chain import LiveChainClient, parse_mint  # noqa: E402

FIXTURES = APP_DIR / "fixtures"


def _save(dest, name, method, payload, manifest):
    (dest / name).write_text(json.dumps(payload, indent=2))
    manifest.append({"file": name, "rpc_method": method, "status": 200,
                     "captured_at_utc": datetime.now(timezone.utc).isoformat()})
    print(f"  {name}: captured")


def _record_failure(name, method, error, manifest):
    manifest.append({"file": name, "rpc_method": method, "status": "error",
                     "error": str(error)[:300],
                     "captured_at_utc": datetime.now(timezone.utc).isoformat()})
    print(f"  {name}: FAILED ({str(error)[:100]})")


def capture_for(slug, address, client=None):
    client = client or LiveChainClient(retries=3, backoff=5.0)
    dest = FIXTURES / slug
    dest.mkdir(parents=True, exist_ok=True)
    manifest_path = dest / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {
        "token_address": address, "network": "solana", "files": []}
    kept = [e for e in manifest["files"] if not e.get("rpc_method")]
    chain_entries = []

    mint = None
    try:
        payload = client.get_account_info(address)
        mint = parse_mint(payload)
        _save(dest, "chain_account.json", "getAccountInfo", payload, chain_entries)
    except Exception as e:
        _record_failure("chain_account.json", "getAccountInfo", e, chain_entries)

    largest_ok = False
    try:
        payload = client.get_largest_accounts(address)
        _save(dest, "chain_largest.json", "getTokenLargestAccounts", payload, chain_entries)
        largest_ok = True
    except Exception as e:
        _record_failure("chain_largest.json", "getTokenLargestAccounts", e, chain_entries)

    if not largest_ok and mint:
        try:
            payload = client.get_program_accounts(mint["program_id"], address)
            _save(dest, "chain_accounts.json", "getProgramAccounts", payload, chain_entries)
        except Exception as e:
            _record_failure("chain_accounts.json", "getProgramAccounts", e, chain_entries)

    manifest["files"] = kept + chain_entries
    manifest_path.write_text(json.dumps(manifest, indent=2))
    return chain_entries


def main(argv):
    slugs = argv[1:]
    if not slugs:
        slugs = [d.name for d in sorted(FIXTURES.iterdir())
                 if d.is_dir() and not d.name.startswith("_")]
    client = LiveChainClient(retries=3, backoff=5.0)
    for slug in slugs:
        manifest = json.loads((FIXTURES / slug / "manifest.json").read_text())
        address = manifest["token_address"]
        print(f"== {slug} {address}")
        capture_for(slug, address, client)
    print("done")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
