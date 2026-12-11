# CoinGecko Long Tail — AI Agents track: build spec (prepared 2026-12-10)

Status: KEY CLAIM APPROVED by user 2026-12-10 09:07 IST. Step 1 DONE 09:14 IST: Superteam profile live at https://superteam.fun/earn/t/destro82d (verified: Based in India; Frontend/Backend/Mobile/Blockchain). Superteam auto-created a payout wallet for the account (address to be recorded; receive-only until payout verified) and shows 3 submission credits — Earn gates submissions on credits (1 per submission, monthly renewal), so the CoinGecko final submission spends 1; do not waste credits on test submissions. Step 2 DONE 09:20 IST: key form submitted; confirmation screen received ("You're registered for the Solana hackathon API access!") — key details to be emailed to gameropyyy@gmail.com, Analyst access ends 31 Dec 2026. Tracks ticked: AI Agents + Analytics, Data & Media (interest only; final track chosen at submission). Key LANDED and VERIFIED 09:23 IST: stored in Secure Vault (custom.coingecko), /key call returned 500 req/min + 500,000 monthly calls, trending_pools returned 20 live Solana pools. Helper: ~/workspace/custom-connectors/custom.coingecko/bin/coingecko.py (key-info / get <path>). Dec 12 key check removed as moot. Superteam payout wallet recorded 09:21 IST: 8AEVymZYxzhVKdzgMrnHuCdJ24f6n7huWRS7s6vDMyBJ (on-chain: 0 lamports, unfunded fresh wallet; receive-only until payout route verified). Key handover when it lands: Secure Vault entry, never chat/repo. BUILD APPROVED by user 2026-12-10 11:11 IST ("ofc u can build we will follow your plan exactly") — decision pulled forward from Dec 11. Skeleton build starts today in background (farming 13:35 + desk 17:35 keep priority in their chat). Angle per DECISION_BRIEF.md: prevention-first pre-entry gate, PASS/CAUTION/FAIL verdict first, published rubric, every figure sourced. Tracked item: goal_28be2f3cfab1.
Free Analyst key claim deadline: 2026-12-12 23:59 UTC. Submission deadline: 2026-12-15 23:59 UTC.
Prizes (cash): $3,000 / $2,000 / $1,250 USDC (1st–3rd). Base case: $0 prize + reusable agent below.

## The agent: token due-diligence memo agent
Input: a token ticker or Solana token address.
Output: a short memo where every number links back to the data behind it — no invented figures.

Pipeline:
1. Fetch (CoinGecko API, core data source): coin/token info, price history, liquidity pools,
   top holders, security flags, same-category comparables.
2. Solana integration: read onchain pool data for the token; optional read-only wallet
   connect showing the user's holdings of that token. No fund movement.
3. Score (published rubric, shown in the memo): liquidity depth, holder concentration,
   mint/freeze authority risk, token age, volume trend, price volatility.
4. Memo: verdict line first, then evidence table (each figure sourced), risks, comparables.
5. UI: one simple web page — paste address, get memo. Plus a 3-minute demo video.

Submission needs: public GitHub repo, live demo link, 3-min video, README with setup steps,
"How CoinGecko API is used" + "How Solana is used" sections, screenshots, .env.example (no keys).

## Why it is reusable (the base-case asset)
- Data layer (fetch + cache + source-tagging) re-points at any API, not just CoinGecko.
- Scoring + memo layer is theme-independent: swap the rubric, keep the engine.
- Reuse paths, in order:
  1. make.fun trading/desk work — grounded market notes before any trading-race entry.
  2. Next Superteam / Devpost hackathon — same engine, new data source and story.
  3. Superteam projects/grants applications — public proof we ship working agents.
  4. Our own pre-entry checks — due diligence on any token/comp before money moves.
- Honest limit: reuse is an asset, not cash. It pays only when we actually redeploy it.

## Build gates (kill criteria)
- 2026-12-10 11:11 IST: BUILD APPROVED by user. Skeleton starts today (background; farming/desk keep priority).
- 2026-12-12 18:00 IST gate: skeleton fetches real data end-to-end (data layer + rubric + memo v0). Fail = abort or descope, report honestly.
- 2026-12-13 18:00 IST gate: memo pipeline end-to-end on 3 test tokens, every figure sourced, PASS/CAUTION/FAIL verdicts sensible.
- 2026-12-14 18:00 IST gate: UI + README + demo video + screenshots packaged; public repo pushed.
- 2026-12-15 ~20:00 IST: user submits (1 credit, AI Agents track) with buffer before 23:59 UTC deadline; never commit the API key.
Cost: $0 (free Analyst key to 31 Dec; free-tier tooling). Main cost is build time Dec 11–15,
which is why today (Dec 10) stays 100% farming + desk.
