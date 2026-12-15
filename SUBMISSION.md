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

Most gates tell you a token looks risky. Pre-Entry Gate shows its work like
an auditor: the verdict comes first, the scoring rules are published before
the evidence, every number is traced to the exact CoinGecko field behind it,
missing data counts against the token instead of being hidden, and a
separate audit program re-derives every figure from the raw API responses to
prove the memo didn't invent anything. It is the gate another agent can call
mid-decision — and its FAIL you can verify line by line.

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
(30-token cohort gated 2026-12-11 with verdicts frozen, outcomes scored
2026-12-15 under definitions fixed in advance, full table published) is in
proofpack/PROOF_PACK.md: PASS survival 5/5 (100%, 0 misses), CAUTION 3 of 4
collapsed/fell hard, FAIL catch rate 5/21 (24% — 16 FAILs survived, mostly
frozen thin-liquidity pools; FAIL meant no safe exit, not collapse within
four days), DATA GONE 0. Honest caveat: 30 tokens over four days is a small,
short sample — measured evidence, not a guarantee.

## Short answers (paste if the form asks)

How is CoinGecko used? CoinGecko is the core data source: token price,
market cap and 24h volume; GT Score, mint/freeze authority and holder
distribution from Token Info; top holders for concentration; pool list for
main-pool liquidity, volume and age; daily OHLCV for volatility; megafilter
for comparables; wallet balances/PnL for optional exposure context. Every
figure in the memo names the exact CoinGecko field behind it, and missing
data (e.g. null holder data on new tokens) is scored against the token,
never hidden.

How is Solana used? Solana is the chain under analysis end to end, read
directly via public JSON-RPC (no key): getAccountInfo verifies mint/freeze
authorities and decodes Token-2022 extensions (permanent delegate, transfer
hook, transfer fee, frozen default state); holder shares are cross-checked
on-chain. Chain values outrank the index and any disagreement is printed in
the memo — this caught a live permanent delegate the index alone scored
CAUTION. Read-only; no funds move, no signing requested.

## Links

- Live demo (no key needed): https://destro82d.github.io/pre-entry-gate/
- GitHub repo: https://github.com/Destro82d/pre-entry-gate
- Proof pack: https://github.com/Destro82d/pre-entry-gate/blob/main/proofpack/PROOF_PACK.md (PASS 5/5 survived, CAUTION 3/4 fell hard, FAIL catch 5/21 (24%), 0 misses, 0 DATA GONE; small 4-day sample)
- Demo video (126s, on X): https://x.com/destroop673/status/2131983454812447222
- Superteam profile: https://superteam.fun/earn/t/destro82d

## What to click (submission walkthrough)

1. Open the listing: https://superteam.fun/earn/listing/long-tail-ai-agents-with-coingecko-data/
2. Click **Submit** (AI Agents track). Confirm the credit prompt shows 3 → 2.
3. Title: paste the project title above.
4. Description: paste the description above (proof-pack numbers included).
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
- [x] proofpack/PROOF_PACK.md present and linked from README (scored Dec 15: PASS 5/5, CAUTION 3/4 fell hard, FAIL 5/21, 0 misses, 0 DATA GONE)
