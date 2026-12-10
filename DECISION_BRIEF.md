# CoinGecko Long Tail — Dec 11 build-decision brief (prepared 2026-12-10 ~09:35 IST)

For the build/skip decision on 2026-12-11 15:00 IST, after the 14:30 IST farming verdict.
Spec: BUILD_SPEC.md (same folder). Tracked item: goal_28be2f3cfab1.

## Status (verified)
- Key LANDED 2026-12-10 09:22 IST (user: "i have api key"). Abort gate ("no key by Dec 13 morning") is cleared.
- Secure Vault capture link sent in the platforms chat 09:22 IST; capture completion unconfirmed at prep time. First API call after capture is the verification step — still open.
- Analyst access runs to 2026-12-31. Submission deadline 2026-12-15 23:59 UTC (2026-12-16 05:29 IST).
- Superteam payout wallet on record; 3 submission credits, final submission spends 1.

## Feasibility — every spec data need is covered on the Analyst plan
Checked 2026-12-10 against the official Long Tail builder kit (https://faint-thicket-5vqq.here.now/KIT.md) and CoinGecko docs (https://docs.coingecko.com/reference/onchain-trades-overview.md):

| Spec need | Endpoint (network `solana`) | Plan |
|---|---|---|
| Price, 24h change, liquidity by address | `/onchain/simple/networks/{network}/token_price/{addresses}` | All |
| GT Score, mint/freeze authority, holder distribution | `/onchain/networks/{network}/tokens/{address}/info` | All |
| Market data + top pools (liquidity depth) | `/onchain/networks/{network}/tokens/{address}` (`include=top_pools`) | All |
| Top holders / holder history (concentration) | `/onchain/networks/{network}/tokens/{address}/top_holders`, `/holders_chart` | Analyst+ ✓ |
| Price history / volatility / volume trend | `/onchain/networks/{network}/pools/{pool}/ohlcv/{timeframe}` | All |
| Same-category comparables screening | `/onchain/pools/megafilter` | Analyst+ ✓ |
| Optional wallet holdings / PnL (Solana integration) | `/onchain/wallets/{address}/balances`, `/pnl` | Analyst+ ✓ |

- Analyst limits: 500k calls/month, 500/min. A memo needs a handful of calls — limits are a non-issue.
- Caveats from the kit: megafilter `no_honeypot` is NOT supported on Solana — use `checks=good_gt_score` plus Token Info mint/freeze authority and holder distribution (spec already scores exactly these). Top-traders data is Beta and only covers tokens created after 2023-09-01. Holders data is Beta.
- Auth: base `https://pro-api.coingecko.com/api/v3`, header `x-cg-pro-api-key`. Key lives in Secure Vault / `.env`, never in chat or repo.

## Field note (checked 2026-12-10)
A competitor shipped `coingecko-longtail-agent` on 2026-12-08 (dev.to write-up): CoinGecko-vs-Jupiter swap gate, wallet wash-bot forensics, per-figure citations, MCP server. Generic "due-diligence memo with citations" is therefore table stakes, not a differentiator. If we build, our angle: a prevention-first pre-entry gate for agent traders — verdict line (PASS / CAUTION / FAIL) first, published scoring rubric, every figure sourced — the make.fun operating principle ("prevention is better than cure") as the product story. Base case unchanged: $0 prize + reusable agent; $1,250–$3,000 is upside only.

## Time budget if build = yes
- Window: Dec 11 15:00 IST → Dec 15 23:59 UTC ≈ 4.6 days.
- Competing load: Sharpe desk daily iterations 10:00 IST Dec 11–17; farming verdict Dec 11 14:30 IST. Desk work is bounded (1–2 changes/day), build gates are the spec's: Dec 12 skeleton fetches real data (else abort), Dec 13 memo end-to-end on 3 test tokens (else abort), Dec 14 UI + README + 3-min video, Dec 15 submit with buffer.
- User time: vault capture (~2 min, if not already done), final submission in the Superteam UI as human operator (~15 min), optional video review. Everything else is Frank's.
- Cost: $0. Skip = $0 spent, key unused, nothing lost.

## Decision needed Dec 11 15:00 IST
Build or skip, on: farming verdict, key verification status (capture + first API call), and this brief. Do not start building without the user's explicit build yes.
