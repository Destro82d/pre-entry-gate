#!/usr/bin/env python3
"""Hardening tests: edge cases must fail cleanly (no stack traces).

Run from the coingecko-agent/ folder:
  python3 -m app.tools.test_hardening

Covers: invalid/empty/Ethereum-style addresses across the memo CLI, MCP
tools and web UI; unknown tokens and no-pool tokens; live mode without an
API key; malformed JSON-RPC; and a SYNTHETIC Token-2022
defaultAccountState=frozen fixture proving hard FAIL #7 fires (built from
the FUNNY capture at test time, deleted afterwards — never shipped as a
demo token).
"""
import json
import os
import shutil
import subprocess
import sys
import threading
import urllib.error
import urllib.request
from pathlib import Path

os.environ.pop("COINGECKO_API_KEY", None)

from ..chain import FixtureChainClient  # noqa: E402
from ..client import (CoinGeckoError, FixtureClient, GateInputError,  # noqa: E402
                      validate_solana_address)
from ..fetch import fetch_token  # noqa: E402
from ..memo import render, run  # noqa: E402
from ..mcp_server import handle  # noqa: E402
from ..rubric import score  # noqa: E402

APP_DIR = Path(__file__).resolve().parent.parent
ROOT = APP_DIR.parent
WSOL = "So11111111111111111111111111111111111111112"
FUNNY = "GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump"
UNKNOWN_VALID = "11111111111111111111111111111111"  # valid base58/32 bytes, no fixtures
ETH_ADDR = "0x742d35Cc6634C0532925a3b844Bc454e4438f44e"

FAILURES = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        FAILURES.append(name)


def cli(*args):
    env = {k: v for k, v in os.environ.items() if k != "COINGECKO_API_KEY"}
    p = subprocess.run([sys.executable, "-m", "app.memo", *args],
                       capture_output=True, text=True, cwd=ROOT, env=env, timeout=60)
    return p.returncode, (p.stdout + p.stderr)


def test_validation():
    for addr, frag in [("garbage", "invalid Solana token address"),
                       ("", "token address is required"),
                       (ETH_ADDR, "Ethereum"),
                       ("So1111111111111111111111111111111111111111!", "invalid Solana"),
                       (12345, "invalid Solana")]:
        try:
            validate_solana_address(addr)
            check(f"validate rejects {addr!r}", False, "no error raised")
        except GateInputError as e:
            check(f"validate rejects {addr!r}", frag in str(e), str(e)[:90])
    check("validate accepts WSOL", validate_solana_address(WSOL) == WSOL)
    check("validate accepts unknown-but-valid", validate_solana_address(UNKNOWN_VALID) == UNKNOWN_VALID)


def test_memo_cli():
    cases = [
        (("garbage", "--fixtures"), "invalid Solana token address"),
        (("", "--fixtures"), "token address is required"),
        ((ETH_ADDR, "--fixtures"), "Ethereum"),
        (("garbage",), "invalid Solana token address"),
        ((UNKNOWN_VALID, "--fixtures"), "no captured demo data"),
        ((UNKNOWN_VALID,), "live mode needs a CoinGecko API key"),
        ((WSOL,), "live mode needs a CoinGecko API key"),
        ((WSOL, "--fixtures", "--wallet", "garbage"), "invalid Solana wallet address"),
    ]
    for args, frag in cases:
        rc, out = cli(*args)
        check(f"memo CLI {' '.join(args) or '(empty)'}",
              rc == 1 and frag in out and "Traceback" not in out,
              out.strip().splitlines()[-1][:100] if out.strip() else "")
    rc, out = cli(WSOL, "--fixtures")
    check("memo CLI valid fixture run", rc == 0 and "VERDICT: PASS" in out)


def _mcp_call(tool, arguments, mid=1):
    resp = handle({"jsonrpc": "2.0", "id": mid, "method": "tools/call",
                   "params": {"name": tool, "arguments": arguments}})
    result = resp["result"]
    return result["isError"], result["content"][0]["text"]


def test_mcp():
    for addr, frag in [("garbage", "invalid Solana token address"),
                       ("", "token address is required"),
                       (ETH_ADDR, "Ethereum"),
                       (UNKNOWN_VALID, "No captured demo data")]:
        is_err, text = _mcp_call("gate_check", {"token_address": addr})
        check(f"MCP gate_check {addr!r}", is_err and frag in text and "Traceback" not in text,
              text[:90].replace("\n", " "))
    is_err, text = _mcp_call("gate_check", {"token_address": WSOL, "wallet": "garbage"})
    check("MCP gate_check bad wallet", is_err and "wallet address" in text, text[:90])
    is_err, text = _mcp_call("gate_explain_verdict", {"token_address": "garbage"})
    check("MCP explain garbage", is_err and "invalid Solana" in text, text[:90])
    is_err, text = _mcp_call("gate_check", {"token_address": WSOL})
    check("MCP gate_check WSOL", not is_err and '"verdict": "PASS"' in text)
    resp = handle(["not", "a", "dict"])
    check("MCP malformed request", resp["error"]["code"] == -32600)
    is_err, _text = _mcp_call("gate_check", "not-a-dict")
    check("MCP non-dict arguments", is_err)


class StubClient:
    """Live-mode stand-in: token exists but has no pools."""

    def get(self, path, params=None):
        if path.endswith("/pools"):
            return {"data": []}
        if "/info" in path:
            return {"data": {"attributes": {"name": "NoPool", "symbol": "NOPOOL",
                                            "gt_score": 50.0, "mint_authority": "no",
                                            "freeze_authority": "no",
                                            "holders": {"count": 10,
                                                        "distribution_percentage": {"top_10": 30.0}}}}}
        if "token_price" in path:
            return {"data": {"attributes": {"token_prices": {}}}}
        if "megafilter" in path:
            return {"data": []}
        return {"data": {"attributes": {"name": "NoPool", "symbol": "NOPOOL",
                                        "price_usd": "0.01", "market_cap_usd": "1000",
                                        "fdv_usd": "1000"}}}


class DeadClient:
    """Live-mode stand-in: CoinGecko knows nothing about this address."""

    def get(self, path, params=None):
        raise CoinGeckoError(404, "token not found")


def test_no_pool_and_unknown():
    facts, ctx = fetch_token(StubClient(), UNKNOWN_VALID)
    result = score(facts)
    memo = render(facts, ctx, result, mode="live")
    check("no-pool token renders memo",
          "no Solana pool found" in memo and result["verdict"] == "FAIL",
          f"verdict {result['verdict']} score {result['total']}")
    facts, ctx = fetch_token(DeadClient(), UNKNOWN_VALID)
    result = score(facts)
    memo = render(facts, ctx, result, mode="live")
    check("unknown token renders memo with data gaps",
          "CoinGecko returned no data" in memo and result["verdict"] == "FAIL",
          f"verdict {result['verdict']} score {result['total']}")


def test_synthetic_frozen():
    """SYNTHETIC fixture: FUNNY capture + defaultAccountState=frozen.

    Proves hard FAIL #7 fires on chain evidence alone. The synthetic
    fixture directory is created for this test and deleted afterwards.
    """
    slug = "_synthetic_frozen_test"
    dest = APP_DIR / "fixtures" / slug
    shutil.rmtree(dest, ignore_errors=True)
    shutil.copytree(APP_DIR / "fixtures" / "funny", dest)
    try:
        chain_path = dest / "chain_account.json"
        payload = json.loads(chain_path.read_text())
        info = payload["result"]["value"]["data"]["parsed"]["info"]
        info.setdefault("extensions", []).append(
            {"extension": "defaultAccountState",
             "state": {"accountState": "frozen"}})
        chain_path.write_text(json.dumps(payload, indent=2))

        _memo, base = run(FUNNY, fixtures=True)
        check("SYNTHETIC baseline FUNNY is CAUTION without frozen state",
              base["verdict"] == "CAUTION"
              and not any("default account state" in h for h in base["hard_fails"]))

        client = FixtureClient(slug)
        chain_client = FixtureChainClient(slug)
        from datetime import datetime, timezone
        as_of = datetime.fromisoformat(client.captured_at.replace("Z", "+00:00")) \
            if client.captured_at else datetime.now(timezone.utc)
        facts, ctx = fetch_token(client, FUNNY, as_of=as_of, chain_client=chain_client)
        result = score(facts)
        frozen_fails = [h for h in result["hard_fails"] if "default account state" in h]
        check("SYNTHETIC frozen default state fires hard FAIL #7",
              result["verdict"] == "FAIL" and len(frozen_fails) == 1,
              frozen_fails[0][:110] if frozen_fails else "no frozen hard fail found")
        state_fact = next(f for f in facts if f.key == "chain_default_account_state")
        check("SYNTHETIC frozen fact is chain-sourced",
              state_fact.raw == "frozen" and "defaultAccountState" in state_fact.source)
    finally:
        shutil.rmtree(dest, ignore_errors=True)


def test_server():
    from http.server import ThreadingHTTPServer
    from ..server import Handler
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{port}"

    def req(path, data=None):
        r = urllib.request.Request(base + path, data=data)
        try:
            with urllib.request.urlopen(r, timeout=10) as resp:
                return resp.status, resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode("utf-8", "replace")

    try:
        status, body = req("/")
        check("server GET /", status == 200 and "Run gate" in body and "Traceback" not in body)
        status, body = req("/gate", b"demo=wsol")
        check("server POST /gate demo", status == 200 and "PASS" in body)
        status, body = req("/gate", b"address=garbage")
        check("server POST /gate garbage", status == 400 and "invalid Solana token address" in body
              and "Traceback" not in body, f"status {status}")
        status, body = req("/gate", b"address=")
        check("server POST /gate empty", status == 400 and "Pick a demo token" in body)
        status, body = req("/gate", f"address={ETH_ADDR}".encode())
        check("server POST /gate 0x address", status == 400 and "Ethereum" in body)
        status, body = req("/gate", f"address={UNKNOWN_VALID}".encode())
        check("server POST /gate unknown valid (demo mode)",
              status == 400 and "valid Solana address" in body)
        status, body = req("/gate", b"demo=funny&wallet=garbage")
        check("server POST /gate bad wallet", status == 400 and "wallet address" in body)
        status, body = req("/nope")
        check("server GET bad route", status == 404 and "Traceback" not in body)
        status, body = req("/api/demo?slug=nope")
        check("server GET /api/demo bad slug", status == 404)
        status, body = req("/api/demo?slug=wsol")
        check("server GET /api/demo wsol", status == 200 and '"verdict": "PASS"' in body)
        status, body = req("/demo/wsol?wallet=garbage")
        check("server GET /demo bad wallet", status == 400 and "wallet address" in body)
        status, body = req("/gate", b"demo=wsol&address=garbage")
        check("server POST demo overrides stray address", status == 200 and "PASS" in body)
    finally:
        server.shutdown()
        server.server_close()


def main():
    test_validation()
    test_memo_cli()
    test_mcp()
    test_no_pool_and_unknown()
    test_synthetic_frozen()
    test_server()
    print()
    if FAILURES:
        print(f"HARDENING TEST FAIL: {len(FAILURES)} case(s): {', '.join(FAILURES)}")
        return 1
    print("HARDENING TEST PASS: all edge cases fail cleanly, no stack traces.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
