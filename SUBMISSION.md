# Superteam submission — ready to paste

Track: **AI Agents** (Long Tail: AI Agents with Coingecko Data)
Deadline: 2026-12-15 23:59 UTC · Target submit: 2026-12-15 ~20:00 IST
Submitter: @destro82d (destro p) · Spends 1 of 3 submission credits

## Project title

Pre-Entry Gate — the token risk gate another agent can call

## One-line pitch

Paste a Solana token address (or let your agent call it over MCP) and get a
verdict first — PASS, CAUTION, or FAIL — with every figure traced to its
CoinGecko source field, authorities verified directly on Solana RPC, and an
independent audit program that proves the memo invented nothing.

## Description (paste into the submission form)

Every other gate in this track tells you a token looks risky. Pre-Entry Gate
is the one that shows its work like an auditor: the verdict comes first, the
scoring rules are published before the evidence, every number is traced to
the exact CoinGecko field behind it, missing data counts against the token
instead of being hidden, and a separate audit program re-derives every figure
from the raw API responses to prove the memo didn't invent anything. It is
the gate another agent can call mid-decision — and the only one whose FAIL
you can verify line by line.

How it works: CoinGecko API data (price, liquidity, GT Score, holder
concentration, OHLCV, megafilter comparables, wallet balances/PnL) feeds a
published 100-point rubric with hard-FAIL overrides. Authorities and
Token-2022 extensions are then verified directly on Solana RPC — chain wins
over the index — which caught a live permanent delegate on a token that
scored 58/100 (ANT: CAUTION on index data, FAIL on chain truth). An
exit-impact model answers "can I actually get out?", wallet context answers
"what do I lose if this fails?" (demo: $21,045.37 — 66.63% of a real
holder's wallet — sitting in a CAUTION token), and a watchlist loop re-gates
positions daily and reports only verdict changes.

Surfaces: one-page web UI, verdict-first memo CLI, batch scan over trending
cohorts, watchlist briefs, and a 4-tool MCP server (gate_check,
gate_scan_new_pools, gate_explain_verdict, rubric) so other agents call the
gate before entering. Python 3 standard library only; fixture mode runs the
full pipeline with no key on real captured data. A measured proof pack
(30-token cohort gated 2026-12-11, outcomes scored 2026-12-15, full table
with misses) is in proofpack/PROOF_PACK.md.

## Links

- Live demo (no key needed): https://destro82d.github.io/pre-entry-gate/
- GitHub repo: https://github.com/Destro82d/pre-entry-gate
- Demo video (126s, on X): https://x.com/destroop673/status/2131983454812447222
- Superteam profile: https://superteam.fun/earn/t/destro82d

## What to click (submission walkthrough)

1. Open the listing: https://superteam.fun/earn/listing/long-tail-ai-agents-with-coingecko-data/
2. Click **Submit** (AI Agents track). Confirm the credit prompt shows 3 → 2.
3. Title: paste the project title above.
4. Description: paste the description above (proof-pack line included once
   proofpack/PROOF_PACK.md exists; if it does not, delete that sentence).
5. Demo link: the live demo URL above. Repo link: the GitHub URL above.
   Video link: the demo video URL above.
6. Screenshots: upload app/examples/screenshot_fail.png,
   screenshot_caution.png, screenshot_wallet_crop.png,
   screenshot_fail_delegate.png.
7. Preview, verify every link opens, then submit. Screenshot the receipt.

## Pre-submit verification (all must be true)

- [ ] Repo public, README renders, architecture diagram shows
- [ ] Live demo loads; WEIRDCAT FAIL, FUNNY wallet exposure, watchlist card visible
- [ ] Video plays logged-out, under 3 minutes, hosted on YouTube/Loom/X (listing requirement re-read 2026-12-13; GitHub blob link alone does not meet it — replace the Links video URL with the uploaded link before submitting)
- [ ] `python3 -m app.audit funny app/examples/funny_wallet.md` → AUDIT PASS
- [ ] No API key anywhere in the repo (grep clean)
- [ ] proofpack/PROOF_PACK.md present and linked from README
