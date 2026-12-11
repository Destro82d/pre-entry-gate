# WIN PLAN — Long Tail AI Agents track, aim 1st ($3,000)

Prepared 2026-12-10. Sources cited inline; anything not verified is marked **unverified**.
Our entry today: prevention-first pre-entry gate (PASS/CAUTION/FAIL verdict first,
published 100-pt rubric + 5 hard-FAIL overrides, every figure source-tagged, independent
audit script). Skeleton audited on 3 real tokens; CLI + fixtures only, no UI/MCP yet.

## 1. How this track is judged (official)

From the listing's "What judges look for" — five criteria, **no published weights**:

- **Usefulness:** a real problem for a specific user. "Would someone use it next week?"
- **Coingecko data at work:** the data drives the product, and it's used well.
- **Execution:** it works end to end, and a judge can run it from the README.
- **Solana integration:** meaningful use of Solana — onchain data, wallets, payments,
  programs, Actions or Blinks.
- **Design and demo:** clear UX and a clear 3-minute story.

Track lens, verbatim: *"does it act reliably on its own, and are its answers grounded
in data?"* Prizes: 1st $3,000 / 2nd $2,000 / 3rd $1,250 USDC (plus API plans);
4th–5th API plan only. "Places can go unawarded" — entries must meet the judging bar.

Source: https://superteam.fun/earn/listing/long-tail-ai-agents-with-coingecko-data/

Two uncomfortable facts from the same page:

- **Idea #1 on the listing is literally our product**: "Token due-diligence agent…
  writes a short memo in which every figure links to the data behind it." Our concept
  is the prompt, not a differentiator. We win on execution and angle or not at all.
- Idea #5 ("Price check for agent trades… flags or blocks the trade") is the
  strongest rival's product. The listing's own ideas map 1:1 onto the visible field.

Builder kit signals (https://faint-thicket-5vqq.here.now/KIT.md):

- Pushes builders to CoinGecko MCP + Agent Skill for building; the AI Agents
  reference recipe is a "24/7 market agent" (news briefs tied to wallet holdings,
  every number from a tool call). Reskinned recipes are explicitly not prize-eligible.
- Wallet endpoints get a full section (balances, PnL, transfers, trades) — wallet
  context is a kit-endorsed depth signal.
- Kit rules we already meet: CoinGecko core, Solana use, README sections, attribution.
  One rule to respect in UI copy: "Any scores, labels or trading decisions you compute
  are yours, not Coingecko fields. Say so in the UI."

## 2. The field (visible entries, 2026-12-10)

Total submission count is **unverified** — Superteam does not publish a live count on
the fetched pages, and most entries land in the final 48h. What is public today:
**at least 8 identifiable AI-Agents-track projects**, plus 3 more MCP servers listed
on Glama that appear to be entries (marked unverified). The dominant theme is
exactly ours: rug/risk gating for agents. This is the most crowded corner of the track.

| Entry | Angle | Strengths | Gaps we can exploit |
|---|---|---|---|
| **coingecko-longtail-agent** (xgbtxy) — strongest rival | Pre-trade swap gate + wash forensics + Blinks attestation, live on Cloudflare Workers | Live demo UI ("3-Min Judge Terminal"), 5-tool Streamable HTTP MCP, Jupiter spot-vs-exec gap (SAFE/WARN/BLOCK), /why-moved wash-bot forensics (300-trade ping-pong), Solana Actions/Blinks v2 unsigned Memo proofs, x402 paywall, official MCP Registry + x402scan 0-error listing, 44s HD video, screenshots, SUBMISSION.md + DEMO_SCRIPT.md, 29 commits | Sprawling: x402/Apify/Blinks plumbing dilutes the core story; risk score is heuristic and self-admitted ("not a security guarantee"); no published rubric bands or hard-FAIL table a judge can audit line-by-line; citations are endpoint-level, no independent re-extraction audit |
| **SolGuard MCP** (cocvn157) | Fail-closed 7-invariant policy gate + red-team harness + hash-chained audit ledger | Prompt-injection red-team probes (3 traps), Token-2022 extension decoding (permanentDelegate etc.), SHA-256 hash-chained ledger, 37 tests, live GitHub Pages console, 44s video | ALLOW/DENY binary (no graded CAUTION), CoinGecko usage leans on v2/GeckoTerminal endpoints more than Analyst exclusives (megafilter absent), ledger/hash theatre may read as complexity over usefulness |
| **SolGuard MCP** (OnTechnologyCo) | Due-diligence + Jupiter price guard + 24/7 pool scout, stdio+HTTP MCP, Blinks | Dual-tier client (Pro + keyless public fallback), dashboard, Actions | Overlaps xgbtxy almost feature-for-feature; differentiation unclear from README |
| **SolCheck Agent** (tunansong06-png) | Zero-hallucination research agent, clickable [N] citations to raw payloads | Live console (zero key), stdio MCP (4 tools), batch RPC authority checks (20 mints/1 call), AMM slippage sim, "90–100% of fresh pools failed" live stat, dev.to write-up | README thin (no screenshots section, no rubric), memo quality depends on pipeline narration; no published scoring bands; built also for another buildathon (focus split, unverified impact) |
| **SolSentinel Agent** (joyy28879-netizen) | Autonomous policy-gated agent loop + paper vault + MCP | SSE agent loop (THINK→TOOL→POLICY→DECISION), 5 hard guardrails, $25k paper vault, MCP playground UI, screenshots + demo.mp4, zero-dep Node | CoinGecko depth is markets/trending only (no megafilter, no top_holders, no token info depth); slippage is a constant-product estimate, not a live quote; same author ships a second entry (SolPulse, Analytics track) |
| **Rug Radar** (dayowin123) | Telegram bot: rug score + grounded memo + autonomous scanner + watch alerts | Live bot + daily brief channel (real distribution), Token-2022 extension audit, chain-wins authority reads, Gemini memo with number-validator fallback, /scanwallet, 2:16 video, offline tests | Telegram-only UX (judges must message a bot; Render free tier ~50s cold start), LLM memo is a hallucination surface even with validator, risk score is additive points without published verdict rationale per band |
| **Cushion Capital Agent** (Hexermx) | Mandate-driven autonomous capital agent (trend strategy + drawdown cushion) | Real backtest evidence table vs buy-and-hold, guardrail veto log, decision_log.jsonl audit trail, 16 tests, honest-limitations section | Different game (capital management, 3 blue-chip assets) — weak on long-tail token risk; CoinGecko use is basic (market_chart + simple/price, keyless default); overlaps Trading track more than AI Agents lens |
| **Solana Long Tail Agent** (xiaojiaxiaoce) | 24/7 market monitor: spike/new-listing/whale-proxy detectors + briefings | Scheduled scans + alert history, dashboard, LLM analyst paragraph with deterministic fallback, stdlib Python | Closest to the kit's market-agent recipe (reskin risk), no per-token risk verdict, no MCP, roadmap admits video/screenshots unfinished |
| SolPulse Atlas (joyy28879-netizen) — **Analytics track, not our rival** | Liquidity rotation + holder concentration + shareable SVG cards | Polished data-journalism UI, HHI concentration, Docker, tests, 42s video | Different track; noted only because its holder-concentration visuals set a design bar |
| geckoguard-solana / TailGuard / SlipSentry (Glama listings) | Pre-trade gates with ALLOW/WARN/BLOCK + receipts | MCP-native, Jupiter comparisons | **Unverified** as submitted entries; listed on Glama Dec 2–6 with gate-style descriptions |

Sources: dev.to write-ups
(https://dev.to/xgbtxy/pre-trade-swap-gates-solana-actions-v2-blinks-and-standby-mcp-pay-per-event-actors-practical-2hcb,
https://dev.to/tunansong06png/building-a-zero-hallucination-solana-ai-research-agent-stdio-mcp-server-with-coingecko-api-35ko)
and repos https://github.com/xgbtxy/coingecko-longtail-agent,
https://github.com/joyy28879-netizen/solsentinel-agent,
https://github.com/joyy28879-netizen/solpulse-analytics,
https://github.com/dayowin123/Rug-radar,
https://github.com/Hexermx/cushion-capital-agent,
https://github.com/tunansong06-png/solcheck-agent,
https://github.com/xiaojiaxiaoce/solana-long-tail-agent,
https://github.com/OnTechnologyCo/solguard-mcp,
https://glama.ai/mcp/servers/cocvn157/solguard-mcp-agent.

## 3. Where we currently lose (blunt)

1. **No MCP server.** Every serious rival exposes MCP tools (xgbtxy 5 HTTP tools,
   SolCheck 4 stdio, SolSentinel 4, SolGuard 6). The track lens is "acts reliably on
   its own" for agents — an agent that other agents cannot call reads as a report
   generator, not an agent. This is our #1 gap.
2. **No live demo.** Rivals have clickable consoles (Workers, Pages, GitHub Pages,
   a live Telegram bot). We have a CLI and fixture files. Design/demo is a named
   criterion; today we score near zero on it.
3. **Weakest Solana integration in the field.** We read Solana only through
   CoinGecko endpoints. Rivals read the chain directly: mint/freeze from RPC,
   Token-2022 extensions (permanent delegate, transfer hook — real rug vectors
   CoinGecko's beta data can miss), largest-accounts cross-checks. "Solana
   integration" is a named criterion and we are thinnest exactly there.
4. **No exit reality check.** xgbtxy (Jupiter gap bps), SolGuard (maxSafeTradeUsd),
   SolCheck/SolSentinel (AMM slippage) all answer "can I actually get out?"
   Our liquidity band is a proxy; theirs is a number. Judges who trade will feel this.
5. **No autonomous loop.** Rug Radar scans 24/7 and alerts; SolSentinel runs an
   agent cycle; xiaojiaxiaoce watches on a schedule. We are one-shot. The lens
   phrase "on its own" is aimed at this.
6. **No video, no screenshots, repo not yet public.** Packaging gate is Dec 14;
   rivals shipped these on Dec 7–8. Execution criterion risk until closed.

What we already hold that rivals mostly do not:

- **A published rubric with bands + hard-FAIL overrides, printed in every memo.**
  Rivals publish scores; we publish the decision rules. A judge can disagree with a
  band and still trust the system.
- **An independent audit that re-derives every figure from raw API JSON** (27/27 on
  3 memos, verified). Rivals show citations[]; nobody else ships a re-extraction
  proof a judge can run. This is our sharpest groundedness evidence.
- **Missing-data honesty as a scored behavior** (null holder data → 0 points + named
  risk, proven live on WEIRDCAT). Rug Radar's "+3 per unverifiable check" is the
  only comparable; most rivals silently default.
- **Verdict-first decision framing** (PASS/CAUTION/FAIL + "what would change this
  verdict") vs score-first reports. Matches how an agent trader actually consumes it.

## 4. Differentiation a judge would repeat

"Every other gate in this track tells you a token looks risky. Pre-Entry Gate is the
one that shows its work like an auditor: the verdict comes first, the scoring rules
are published before the evidence, every number is traced to the exact CoinGecko
field behind it, missing data counts against the token instead of being hidden, and
a separate audit program re-derives all 27 figures from the raw API responses to
prove the memo didn't invent anything. It is the gate another agent can call
mid-decision — and the only one whose FAIL you can verify line by line."

## 5. Ranked upgrades (judge impact vs build cost)

| # | Upgrade | What it proves to judges | Effort | Risk |
|---|---|---|---|---|
| 1 | **MCP server** (stdlib Python JSON-RPC stdio): `gate_check_token`, `gate_scan_new_pools`, `gate_explain_verdict`; Claude/Cursor config in README; tools/list + tools/call demo in video | Agent-native: other agents call the gate mid-decision. Directly answers the track lens; closes the gap every rival already closed | 3–4 h | Low — wraps existing engine; stdio JSON-RPC is well-trodden |
| 2 | **Live hosted demo**: one-page UI (paste address → verdict card + evidence table + rubric), hosted free (Cloudflare Worker with key as server secret, or Pages static with live-captured memos + fixture mode). Zero-key judge path must work in <60s | Design/demo criterion; "would someone use it next week" becomes visible instead of claimed | 4–6 h (Worker) / 3 h (static) | Medium — key handling must stay server-side; static fallback de-risks |
| 3 | **Direct Solana RPC verification layer**: `getAccountInfo` mint/freeze + Token-2022 extensions (permanentDelegate, transferHook, transferFee, defaultFrozen) + `getTokenLargestAccounts` cross-check; chain wins over index; new hard FAILs for permanent delegate / transfer hook | Solana integration criterion; catches rug vectors CoinGecko beta data misses; matches Rug Radar/SolGuard depth | 3–4 h | Low — public RPC, stdlib HTTP; rate limits manageable |
| 4 | **Exit-liquidity reality check**: constant-product slippage at $500/$1k/$5k from main-pool reserves + "max safe entry" figure; optional Jupiter quote gap (bps) when reachable | Usefulness: converts "liquidity $X" into "you can exit $Y at <Z% impact" — the field's signature insight, answered our way (sourced, in the rubric) | 2–3 h | Low — math from data already fetched; Jupiter optional |
| 5 | **Proof pack — "the gate vs the last 7 days"**: capture a new_pools cohort, run the gate, then check outcomes (pool died / liquidity pulled / price −80%+); publish the table with methodology and misses included | Usefulness evidence no rival shows: measured prevention, not asserted. Directly supports the 1st-place story | 4–5 h | Medium — small-sample honesty required; outcome labels need care (report method, include false alarms) |
| 6 | **Watchlist / batch scan mode**: `gate scan` over new_pools → verdict table + daily brief markdown; optional re-check alerts on watched tokens | "Acts on its own" lens; turns a memo tool into a running agent | 2–3 h | Low — reuses fetch+rubric per token; watch API-call budget |
| 7 | **Wallet context in the memo**: with `--wallet`, show holdings of the token + unrealized PnL + "your exposure if this FAILs" line (fetch layer already supports balances/PnL) | Personal usefulness; kit-endorsed wallet depth; Solana integration | 1–2 h | Low |
| 8 | **Packaging polish**: architecture diagram, 4 screenshots (FAIL catch, PASS memo, audit run, MCP call), judge quickstart ("60 seconds, no key"), submission text drafted early | Execution + design criteria; judges run it from the README without friction | 2–3 h | Low |

Sequence for Dec 11–14 full focus: 3 → 4 → 1 → 2 → 6 → 7 → 5 → 8.
(Chain truth first because it changes verdicts; MCP+demo next because they change
judge perception; proof pack last because it needs days of cohort data — start its
capture on Dec 11 so outcomes exist by Dec 14.)

## 6. Three-minute demo video script (outline)

- **0:00–0:20 — The catch.** Cold open on a live new pool (WEIRDCAT-style): paste
  address, verdict slams in: **FAIL 21/100** — "$2,279 liquidity, pool born today,
  mint authority live. This is the rug shape." No intro, no logo. The product
  working is the hook.
- **0:20–0:45 — The problem.** "Agents ape first and read later. Paper liquidity
  lies: a pool can show $60k and still eat 4% on exit." One line on prevention:
  the gate runs *before* money moves.
- **0:45–1:25 — The PASS.** Run Wrapped SOL (or a mid token): verdict PASS 92,
  walk the evidence table — click a figure, show the exact CoinGecko field behind
  it; show the rubric bands printed in the memo; show "what would change this
  verdict."
- **1:25–1:50 — The proof.** Run the audit live: 27 figures re-derived from raw
  API JSON, PASS. "Don't trust the memo. Verify it — here's the program that does."
- **1:50–2:30 — The agent calls the gate.** Claude/Cursor via MCP: a trading agent
  asks `gate_check_token` mid-plan, gets FAIL with reasons, and stands down.
  Then the exit check: "max safe entry $X at 2% impact."
- **2:30–2:50 — It runs on its own.** Scan mode over today's new pools: verdict
  table, 90%+ FAIL, daily brief. Wallet line: "you hold this one — here's your
  exposure."
- **2:50–3:00 — Close.** "Prevention is better than cure. Pre-Entry Gate: the
  verdict first, the evidence always, the audit included." Repo + demo links on
  screen. Data by CoinGecko API.

## 7. Honest odds framing

The field is deep and the niche is crowded; xgbtxy's entry is the current bar and
it is a high one (live, MCP, Blinks, video, registry listings). Our path to 1st is
not feature-count — we lose that race. It is: **the most trustworthy decision in
the track** (published rules + independent audit + chain-verified authorities +
measured prevention), packaged so a judge verifies it in 60 seconds and sees an
agent call it in the video. Upgrades 1–4 close every named-criterion gap; upgrade 5
is the story nobody else can tell. Base case remains $0 + a reusable agent; 1st
requires the packaging to be flawless, which is why Dec 14 is a hard gate, not a
nice-to-have.
