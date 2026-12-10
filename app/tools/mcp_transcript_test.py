#!/usr/bin/env python3
"""Drive the MCP server over stdio and record a full transcript.

Usage (from coingecko-agent/): python3 -m app.tools.mcp_transcript_test
Writes app/examples/mcp_transcript.txt and exits non-zero on any failure.
"""
import json
import subprocess
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent.parent
ROOT = APP_DIR.parent
OUT = APP_DIR / "examples" / "mcp_transcript.txt"

FUNNY = "GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump"
WEIRDCAT = "BoJ2Lp8deYSAy7FWCePwiaSduMjYeJsyN6t4aqZWpump"
DEMO_WALLET = "4YsjqttH2XRzeniQviMLJHHcZaBiP1SxsnaJ88VxY4qj"

REQUESTS = [
    {"jsonrpc": "2.0", "id": 1, "method": "initialize",
     "params": {"protocolVersion": "2024-11-05", "capabilities": {},
                "clientInfo": {"name": "transcript-test", "version": "1.0"}}},
    {"jsonrpc": "2.0", "method": "notifications/initialized"},
    {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
     "params": {"name": "gate_check",
                "arguments": {"token_address": FUNNY, "wallet": DEMO_WALLET}}},
    {"jsonrpc": "2.0", "id": 4, "method": "tools/call",
     "params": {"name": "gate_scan_new_pools", "arguments": {"limit": 5}}},
    {"jsonrpc": "2.0", "id": 5, "method": "tools/call",
     "params": {"name": "gate_explain_verdict",
                "arguments": {"token_address": WEIRDCAT}}},
    {"jsonrpc": "2.0", "id": 6, "method": "tools/call",
     "params": {"name": "rubric", "arguments": {}}},
    {"jsonrpc": "2.0", "id": 7, "method": "tools/call",
     "params": {"name": "gate_check", "arguments": {}}},
    {"jsonrpc": "2.0", "id": 8, "method": "tools/call",
     "params": {"name": "gate_explain_verdict",
                "arguments": {"token_address": "11111111111111111111111111111111"}}},
    {"jsonrpc": "2.0", "id": 9, "method": "tools/call",
     "params": {"name": "no_such_tool", "arguments": {}}},
]


def summarize(resp):
    """Trim long memo/rubric bodies so the transcript stays readable."""
    r = json.loads(json.dumps(resp))
    result = r.get("result") or {}
    for item in result.get("content", []):
        text = item.get("text", "")
        if len(text) > 1200:
            item["text"] = text[:1200] + f"\n... [truncated, {len(text)} chars total]"
    return r


def main():
    proc = subprocess.Popen(
        [sys.executable, "-m", "app.mcp_server"], cwd=ROOT,
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    lines = ["# MCP transcript — pre-entry-gate (stdio, fixture mode, real captured data)",
             "# Requests and responses are verbatim JSON-RPC; long bodies are truncated", ""]
    responses = {}
    failures = []
    for req in REQUESTS:
        lines.append(">>> " + json.dumps(req))
        proc.stdin.write(json.dumps(req) + "\n")
        proc.stdin.flush()
        if req.get("id") is None:
            lines.append("<<< (notification, no response)")
            continue
        line = proc.stdout.readline()
        if not line:
            failures.append(f"no response to id {req['id']}")
            break
        resp = json.loads(line)
        responses[req["id"]] = resp
        lines.append("<<< " + json.dumps(summarize(resp), indent=1))
        lines.append("")
    proc.stdin.close()
    proc.wait(timeout=10)

    tools = [t["name"] for t in responses.get(2, {}).get("result", {}).get("tools", [])]
    if tools != ["gate_check", "gate_scan_new_pools", "gate_explain_verdict", "rubric"]:
        failures.append(f"tools/list mismatch: {tools}")
    check = json.loads(responses[3]["result"]["content"][0]["text"])
    if check.get("verdict") != "CAUTION" or not check.get("wallet_context"):
        failures.append("gate_check FUNNY+wallet did not return CAUTION with wallet context")
    scan = json.loads(responses[4]["result"]["content"][0]["text"])
    if not scan.get("rows") or scan["counts"]["PASS"] + scan["counts"]["CAUTION"] + scan["counts"]["FAIL"] == 0:
        failures.append("gate_scan_new_pools returned no verdict rows")
    explain = json.loads(responses[5]["result"]["content"][0]["text"])
    if explain.get("verdict") != "FAIL" or not explain.get("hard_fails"):
        failures.append("gate_explain_verdict WEIRDCAT did not return FAIL with hard fails")
    for rid, label in [(7, "missing token_address"), (8, "unknown token, no key"),
                       (9, "unknown tool")]:
        if not responses[rid]["result"].get("isError"):
            failures.append(f"error case '{label}' did not return isError")
    lines.append(f"# RESULT: {'PASS' if not failures else 'FAIL'} — tools: {', '.join(tools)}")
    for f in failures:
        lines.append(f"# FAILURE: {f}")
    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT}")
    print("tools:", tools)
    print("gate_check:", check.get("verdict"), check.get("score"),
          "| wallet facts:", len(check.get("wallet_context", [])))
    print("scan counts:", scan.get("counts"))
    print("explain:", explain.get("verdict"), explain.get("score"),
          "| hard_fails:", len(explain.get("hard_fails", [])))
    if failures:
        for f in failures:
            print("FAIL", f)
        return 1
    print("MCP TRANSCRIPT TEST PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
