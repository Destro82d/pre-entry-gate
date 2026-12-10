#!/usr/bin/env python3
"""Minimal stdio MCP server for the pre-entry gate (stdlib only).

Lets any MCP-capable agent call the gate as a tool before entering a Solana
token position: prevention as an API, not just a web page.

Run (from the coingecko-agent/ folder):
  python3 -m app.mcp_server

Transport: newline-delimited JSON-RPC 2.0 over stdio (MCP stdio transport).
Tools:
  gate_check(token_address, wallet?) -> verdict, score, evidence, risks
  rubric()                           -> the published scoring rubric

Data: fixture mode serves captured real CoinGecko responses for the four
example tokens with no key; with COINGECKO_API_KEY set in the server
environment, any Solana token address is checked live. The key never leaves
the server process.
"""
import json
import os
import sys

from .client import CoinGeckoError, fixture_slug_for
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
        "name": "rubric",
        "description": ("Return the published 100-point scoring rubric and hard-FAIL "
                        "rules the gate applies, so an agent can reason about a "
                        "verdict before or after calling gate_check."),
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _tool_gate_check(args):
    address = (args.get("token_address") or "").strip()
    wallet = (args.get("wallet") or "").strip() or None
    if not address:
        return {"error": "token_address is required"}, True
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


def _call_tool(name, args):
    if name == "gate_check":
        payload, is_error = _tool_gate_check(args or {})
        return {"content": [{"type": "text", "text": json.dumps(payload, indent=2)}],
                "isError": is_error}
    if name == "rubric":
        return {"content": [{"type": "text", "text": RUBRIC_TEXT}], "isError": False}
    return {"content": [{"type": "text", "text": f"unknown tool: {name}"}], "isError": True}


def handle(msg):
    """Return a response dict, or None for notifications."""
    method = msg.get("method", "")
    mid = msg.get("id")
    params = msg.get("params") or {}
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
        except CoinGeckoError as e:
            result = {"content": [{"type": "text", "text": f"gate error: {e}"}],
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
