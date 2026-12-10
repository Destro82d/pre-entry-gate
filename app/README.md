# Pre-Entry Gate — a prevention-first token risk agent

**Paste a Solana token address. Get a verdict first: PASS, CAUTION, or FAIL —
then the evidence, with every figure traced to the CoinGecko field it came
from.**

Built for the CoinGecko × Superteam "Long Tail" hackathon, AI Agents track.
The product idea is one sentence: *prevention is better than cure*. Most token
tools tell you what a token did. This agent tells you whether an agent trader
should touch it at all — before money moves, not after.

## What it does

1. **Fetch** — pulls price, liquidity, GT Score, mint/freeze authority, holder
   concentration, pool age, volume and volatility for the token from the
   CoinGecko API, then verifies authorities, Token-2022 extensions and holder
   shares directly on Solana RPC (chain wins over the index), and estimates
   exit price impact from pool reserves.
2. **Score** — applies a [published rubric](RUBRIC.md) (100 points across six
   components) plus hard-FAIL rules that override the score.
3. **Memo** — renders a verdict-first memo: verdict, score breakdown, an
   evidence table where every figure names its source endpoint and field,
   named risks, screened comparables, and a "what would change this verdict"
   line.

Missing data is never guessed: it renders as `not reported`, scores 0, and is
named as a risk. An audit script re-extracts every figure from the raw API
responses and proves the memo matches (`python3 -m app.audit`, see below).

## Run it (no API key needed — fixture mode)

Requires Python 3.9+. No third-party packages; standard library only.

```bash
cd coingecko-agent
python3 -m app.memo So11111111111111111111111111111111111111112 --fixtures
```

Fixture mode serves real CoinGecko API and Solana RPC responses captured on
2026-12-10 from `app/fixtures/` (Wrapped SOL — PASS 92, FUNNY — CAUTION 60,
STONK — PASS 89, WEIRDCAT, a brand-new pool token — FAIL 21, and ANT —
FAIL 58: a mid-scoring token the chain layer catches holding a Token-2022
permanent delegate). Captured examples with audits live in `app/examples/`.

## Web UI (one page, no key needed for the demo)

```bash
python3 -m app.server        # http://127.0.0.1:8765
```

Pick a demo token (or paste its address) and click **Run gate**: verdict
banner, score breakdown bars, the sourced evidence table, risks, comparables,
and "what would change this verdict". Demo mode runs entirely on the captured
fixtures — no key, no network. With `COINGECKO_API_KEY` set in the server
environment, any Solana token address can be checked live; the key stays
server-side and is never sent to the browser. An optional wallet address adds
read-only holdings/PnL context.

## For agents: MCP server

The gate is also an MCP tool, so another agent can check a token before
entering a position:

```bash
python3 -m app.mcp_server    # stdio transport, JSON-RPC 2.0
```

Four tools: `gate_check(token_address, wallet?)` (verdict, score, breakdown,
source-tagged evidence, risks, hard-FAIL triggers, comparables, wallet
exposure, full memo); `gate_scan_new_pools(limit?)` (batch verdict table over
a cohort); `gate_explain_verdict(token_address)` (compact verdict + bands +
flip triggers for agent reasoning); `rubric()` (the published rubric). Any
MCP-capable client can connect with a stdio server entry like:

```json
{
  "mcpServers": {
    "pre-entry-gate": {
      "command": "python3",
      "args": ["-m", "app.mcp_server"],
      "cwd": "/path/to/pre-entry-gate",
      "env": { "COINGECKO_API_KEY": "your-key-for-live-mode" }
    }
  }
}
```

Without a key, the tools serve the captured demo tokens and cohort. A
recorded initialize → tools/list → all four tools/call exchange (plus error
cases) lives in `app/examples/mcp_transcript.txt`; regenerate with
`python3 -m app.tools.mcp_transcript_test`.

## Wallet exposure + watchlist

With `--wallet`, the memo and UI add your position in the gated token:
balance, position value, realized/unrealized PnL on that token, and the
exposure line — the amount gone if the token goes to zero, as a share of
your wallet. Demo: FUNNY's #2 holder has $21,045.37 (66.63% of the wallet)
in a CAUTION token (`app/examples/funny_wallet.md`, audited: 58 figures).

```bash
python3 -m app.watch add <token_address> --label "my position"
python3 -m app.watch check --fixtures --wallet <solana_wallet>   # verdict changes only
python3 -m app.watch brief --fixtures --wallet <solana_wallet>   # daily brief markdown
```

Sample brief: `app/examples/watch_brief.md`.

## Run it live (your own CoinGecko key)

```bash
cp app/.env.example .env   # then put your key in .env
export COINGECKO_API_KEY=...   # or export it directly
python3 -m app.memo <token_address>
python3 -m app.memo <token_address> --wallet <solana_wallet>   # optional read-only wallet context
python3 -m app.memo <token_address> --out memo.md              # also writes memo.facts.json
```

## Verify the numbers yourself

```bash
python3 -m app.audit wsol app/examples/wsol.md
```

The audit re-derives every figure from the raw fixture JSON with independent
code and fails loudly on any mismatch — memo, score arithmetic, and verdict
included.

Edge cases fail cleanly too — invalid or Ethereum-style addresses, unknown
tokens, no-pool tokens, and live mode without a key each produce one clear
sentence (never a stack trace) across the CLI, web UI, and MCP tools:

```bash
python3 -m app.tools.test_hardening
```

## How CoinGecko API is used

CoinGecko is the core data source. All calls go to
`https://pro-api.coingecko.com/api/v3` with the `x-cg-pro-api-key` header
(Analyst/Pro auth). Endpoints used, per memo:

| Purpose | Endpoint |
|---|---|
| Price, market cap, 24h volume | `onchain/simple/networks/solana/token_price/{address}` |
| GT Score, mint/freeze authority, holder distribution | `onchain/networks/solana/tokens/{address}/info` |
| Market cap, FDV, supply | `onchain/networks/solana/tokens/{address}?include=top_pools` |
| Top holders (concentration) | `onchain/networks/solana/tokens/{address}/top_holders` |
| Pool list → main pool, liquidity, volume, age | `onchain/networks/solana/tokens/{address}/pools` |
| Daily price history (volatility, volume trend) | `onchain/networks/solana/pools/{pool}/ohlcv/day` |
| Comparables screening | `onchain/pools/megafilter?networks=solana&checks=good_gt_score` |
| Optional wallet context | `onchain/wallets/{address}/balances`, `onchain/wallets/{address}/pnl` |

Notes from live use: `no_honeypot` is not supported on Solana, so the gate
uses `checks=good_gt_score` plus Token Info authority and holder fields.
Comparables exclude pools under 7 days old — their 24h-change figures are
computed off a near-zero base and mislead (observed live during development).
New tokens often return `null` holder data; the gate surfaces that as a named
risk instead of hiding it.

## How Solana is used

Solana is the chain under analysis end to end, and the gate reads it
directly — not only through an index. Per memo, `app/chain.py` calls the
public Solana JSON-RPC endpoint (`https://api.mainnet-beta.solana.com`, no
key): `getAccountInfo` (jsonParsed) verifies the mint's program (SPL Token
vs Token-2022), mint/freeze authorities, decimals and supply, and decodes
Token-2022 extensions — permanent delegate, transfer hook, transfer fee,
default account state, pausable config. Holder shares are cross-checked
on-chain (`getTokenLargestAccounts`, falling back to a capped
`getProgramAccounts` scan). Chain values outrank the CoinGecko index; any
disagreement is printed in the memo. When the public endpoint throttles a
holder call, the memo says "chain check unavailable" and scores
conservatively instead of guessing. Liquidity, pool age and holder labels
come from CoinGecko's Solana endpoints; the optional wallet context reads a
Solana wallet's balances and realized PnL read-only. No funds move and no
signing is requested.

The memo also carries an exit reality check: estimated price impact for
$100 / $500 / $1,000 exits from a constant-product model on the main pool's
reserves (an estimate, not a live quote), plus the largest exit at ≤ 2%
impact. A $500 exit impact above 15% caps the verdict at CAUTION.

## The rubric

Published in full in [RUBRIC.md](RUBRIC.md) and printed in every memo.
Headlines: liquidity depth 25, holder concentration 20, authority safety 20,
GT Score 15, pool age 10, volume & volatility 10. PASS ≥ 70, CAUTION 45–69,
FAIL < 45. Hard FAILs (e.g. liquidity < $2,500; mint authority active with
liquidity < $50k; pool < 1 day old with liquidity < $10k; Token-2022
permanent delegate or transfer-hook program set, chain-verified) override
any score. Authorities are chain-verified via Solana RPC; the index is used
only when the chain check is unavailable.

## Project layout

```
app/
  client.py     CoinGecko Pro client (env key) + fixture mode
  chain.py      direct Solana RPC verification (authorities, Token-2022, holders)
  fetch.py      fetch layer → source-tagged facts (CoinGecko + chain + exit model)
  rubric.py     published scoring + hard-FAIL rules + verdict caps
  memo.py       verdict-first memo CLI (python3 -m app.memo)
  batch.py      batch scan over trending pools / fixtures (python3 -m app.batch)
  watch.py      watchlist loop: add/check/brief (python3 -m app.watch)
  server.py     one-page web UI (python3 -m app.server)
  mcp_server.py MCP stdio server, 4 tools (python3 -m app.mcp_server)
  audit.py      independent figure-traceability audit
  RUBRIC.md     the rubric, published
  fixtures/     captured real API responses + manifests
  examples/     generated memos + .facts.json sidecars
  tools/        fixture capture + MCP transcript + hardening tests (dev only)
```

## Status

Skeleton gate (2026-12-10): data layer, rubric, memo and audit run end-to-end
on real tokens across all three verdict bands (PASS / CAUTION / FAIL), with
the web UI and MCP server working in demo mode. Chain-verification upgrade
(2026-12-10): Solana RPC authorities + Token-2022 extensions + holder
cross-checks, exit-impact model with verdict cap, and batch scan mode
(`python3 -m app.batch`) over trending cohorts — the chain layer flipped one
CAUTION token to FAIL on a live permanent-delegate catch. Demo video,
screenshots and the public repo follow in the Dec 14 packaging gate.

Data by CoinGecko API. This tool is a risk screen, not financial advice.
