#!/usr/bin/env python3
"""Minimal stdio MCP server for the pre-entry gate (stdlib only).

Lets any MCP-capable agent call the gate as a tool before entering a Solana
token position: prevention as an API, not just a web page.

Run (from the coingecko-agent/ folder):
  python3 -m app.mcp_server

Transport: newline-delimited JSON-RPC 2.0 over stdio (MCP stdio transport).
Tools:
  gate_check(token_address, wallet?)  -> verdict, score, evidence, risks
  gate_scan_new_pools(limit?)         -> batch verdict table over a cohort
  gate_explain_verdict(token_address) -> compact verdict + bands + flip triggers
  rubric()                            -> the published scoring rubric

Data: fixture mode serves captured real CoinGecko responses for the four
example tokens with no key; with COINGECKO_API_KEY set in the server
environment, any Solana token address is checked live. The key never leaves
the server process.
"""
import json
import os
import sys

from .client import (CoinGeckoError, GateInputError, fixture_slug_for,
                     validate_solana_address)
from .memo import run
from .rubric import RUBRIC_TEXT

SERVER_INFO = {"name": "pre-entry-gate", "version": "1.0.0"}
DEFAULT_PROTOCOL = "2024-11-05"

TOOLS = [
    {
        "name": "gate_check",
        "description": ("Run the prevention-first pre-entry gate on a Solana token. "
                        "Returns a PASS / CAUTION / FAIL verdict with a 0-100 score, "
                        "the score breakdown, an evidence table where every figure "
                        "names its CoinGecko source field, named risks, hard-FAIL "
                        "triggers, screened comparables, and what would change the "
                        "verdict. Call this BEFORE entering any position in the token. "
                        "Missing data scores 0 and is named as a risk; no figure is "
                        "ever invented."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "token_address": {
                    "type": "string",
                    "description": "Solana token (mint) address to check.",
                },
                "wallet": {
                    "type": "string",
                    "description": "Optional Solana wallet address for read-only holdings/PnL context.",
                },
            },
            "required": ["token_address"],
        },
    },
    {
        "name": "gate_scan_new_pools",
        "description": ("Scan a cohort of Solana tokens through the gate and return a "
                        "verdict table (token, score, PASS/CAUTION/FAIL, top risk) with "
                        "counts. Use it to triage new/trending pools before deeper checks: "
                        "most fresh pools FAIL, and the table shows why. Fixture mode scans "
                        "the captured cohort; live mode (COINGECKO_API_KEY set) scans "
                        "current trending pools."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "limit": {
                    "type": "integer",
                    "description": "Max tokens to scan (default 20, fixture cohort may be smaller).",
                },
            },
        },
    },
    {
        "name": "gate_explain_verdict",
        "description": ("Explain a gate verdict compactly for agent reasoning: the verdict "
                        "and score, the published PASS/CAUTION/FAIL bands, component "
                        "points, hard-FAIL triggers and caps, the top risks, and exactly "
                        "what evidence would change the verdict. Lighter than gate_check "
                        "(no full evidence table or memo)."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "token_address": {
                    "type": "string",
                    "description": "Solana token (mint) address to explain.",
                },
            },
            "required": ["token_address"],
        },
    },
    {
        "name": "rubric",
        "description": ("Return the published 100-point scoring rubric and hard-FAIL "
                        "rules the gate applies, so an agent can reason about a "
                        "verdict before or after calling gate_check."),
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _tool_gate_check(args):
    try:
        address = validate_solana_address(args.get("token_address"))
        wallet = args.get("wallet")
        wallet = validate_solana_address(wallet, label="wallet address") if wallet else None
    except GateInputError as e:
        return {"error": str(e)}, True
    if fixture_slug_for(address):
        memo, sidecar = run(address, wallet=wallet, fixtures=True)
    elif os.environ.get("COINGECKO_API_KEY"):
        memo, sidecar = run(address, wallet=wallet, fixtures=False)
    else:
        return ({"error": "No captured demo data for this address and live mode is off. "
                          "Start the MCP server with COINGECKO_API_KEY set for live "
                          "checks, or use one of the demo tokens in app/fixtures/."}, True)
    result = {
        "verdict": sidecar["verdict"],
        "score": sidecar["score"],
        "verdict_line": sidecar["verdict_line"],
        "token": {"address": address, "name": sidecar.get("name"),
                  "symbol": sidecar.get("symbol")},
        "as_of": sidecar["as_of"],
        "mode": sidecar["mode"],
        "components": sidecar["components"],
        "hard_fails": sidecar["hard_fails"],
        "risks": sidecar["risks"],
        "evidence": sidecar["facts"],
        "comparables": sidecar["comparables"],
        "what_would_change": sidecar["what_would_change"],
        "memo_markdown": memo,
    }
    if sidecar.get("wallet_facts"):
        result["wallet_context"] = sidecar["wallet_facts"]
    if sidecar.get("errors"):
        result["data_gaps"] = sidecar["errors"]
    return result, False


def _run_gate(address, wallet=None):
    """Run the gate in fixture or live mode; return sidecar or raise."""
    address = validate_solana_address(address)
    if wallet:
        wallet = validate_solana_address(wallet, label="wallet address")
    if fixture_slug_for(address):
        _memo, sidecar = run(address, wallet=wallet, fixtures=True)
    elif os.environ.get("COINGECKO_API_KEY"):
        _memo, sidecar = run(address, wallet=wallet, fixtures=False)
    else:
        raise CoinGeckoError(0, "No captured demo data for this address and live mode is off. "
                                "Start the MCP server with COINGECKO_API_KEY set for live "
                                "checks, or use one of the demo tokens in app/fixtures/.")
    return sidecar


def _tool_scan(args):
    from .batch import fixture_addresses, render, scan, trending_addresses
    from .client import LiveClient
    limit = args.get("limit") or 20
    try:
        limit = max(1, min(int(limit), 50))
    except (TypeError, ValueError):
        return {"error": "limit must be an integer"}, True
    if os.environ.get("COINGECKO_API_KEY"):
        addresses = trending_addresses(LiveClient(), limit)
        rows = scan(addresses, fixtures=False)
        mode = "live trending pools"
    else:
        addresses = fixture_addresses(limit)
        rows = scan(addresses, fixtures=True)
        mode = "captured cohort (fixture mode, real data captured 2026-12-10)"
    text, counts = render(rows, f"Gate scan — {mode}")
    return {"mode": mode, "counts": counts, "rows": rows, "table_markdown": text}, False


def _tool_explain(args):
    try:
        address = validate_solana_address(args.get("token_address"))
        sidecar = _run_gate(address)
    except (CoinGeckoError, GateInputError) as e:
        return {"error": str(e)}, True
    return {
        "token": {"address": address, "name": sidecar.get("name"),
                  "symbol": sidecar.get("symbol")},
        "verdict": sidecar["verdict"],
        "score": sidecar["score"],
        "verdict_line": sidecar["verdict_line"],
        "bands": {"PASS": "score >= 70 and no hard FAIL and no cap",
                  "CAUTION": "score 45-69, or PASS capped by exit impact / transfer fee",
                  "FAIL": "score < 45 or any hard-FAIL rule triggered"},
        "components": sidecar["components"],
        "hard_fails": sidecar["hard_fails"],
        "caps": sidecar.get("caps", []),
        "top_risks": sidecar["risks"][:3],
        "what_would_change": sidecar["what_would_change"],
        "chain_status": sidecar.get("chain", {}).get("status"),
        "mode": sidecar["mode"],
        "as_of": sidecar["as_of"],
        "note": "Full sourced evidence: call gate_check. Scoring rules: call rubric.",
    }, False


def _call_tool(name, args):
    if not isinstance(args, dict):
        args = {}
    if name == "gate_check":
        payload, is_error = _tool_gate_check(args or {})
        return {"content": [{"type": "text", "text": json.dumps(payload, indent=2)}],
                "isError": is_error}
    if name == "gate_scan_new_pools":
        payload, is_error = _tool_scan(args or {})
        return {"content": [{"type": "text", "text": json.dumps(payload, indent=2)}],
                "isError": is_error}
    if name == "gate_explain_verdict":
        payload, is_error = _tool_explain(args or {})
        return {"content": [{"type": "text", "text": json.dumps(payload, indent=2)}],
                "isError": is_error}
    if name == "rubric":
        return {"content": [{"type": "text", "text": RUBRIC_TEXT}], "isError": False}
    return {"content": [{"type": "text", "text": f"unknown tool: {name}"}], "isError": True}


def handle(msg):
    """Return a response dict, or None for notifications."""
    if not isinstance(msg, dict):
        return {"jsonrpc": "2.0", "id": None,
                "error": {"code": -32600, "message": "invalid request: expected a JSON-RPC object"}}
    method = msg.get("method", "")
    mid = msg.get("id")
    params = msg.get("params") or {}
    if not isinstance(params, dict):
        params = {}
    if mid is None:
        return None  # notification, e.g. notifications/initialized
    if method == "initialize":
        result = {
            "protocolVersion": params.get("protocolVersion") or DEFAULT_PROTOCOL,
            "capabilities": {"tools": {}},
            "serverInfo": SERVER_INFO,
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        try:
            result = _call_tool(params.get("name", ""), params.get("arguments"))
        except (CoinGeckoError, GateInputError) as e:
            result = {"content": [{"type": "text", "text": f"gate error: {e}"}],
                      "isError": True}
        except Exception as e:  # keep the server alive; no traceback to clients
            print(f"mcp error: {type(e).__name__}: {e}", file=sys.stderr, flush=True)
            result = {"content": [{"type": "text", "text":
                                   "gate error: unexpected failure while running the "
                                   "gate — try again, or check the address and the "
                                   "server's COINGECKO_API_KEY setup."}],
                      "isError": True}
    else:
        return {"jsonrpc": "2.0", "id": mid,
                "error": {"code": -32601, "message": f"method not found: {method}"}}
    return {"jsonrpc": "2.0", "id": mid, "result": result}


def main():
    out = sys.stdout
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = handle(msg)
        if resp is not None:
            out.write(json.dumps(resp) + "\n")
            out.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
