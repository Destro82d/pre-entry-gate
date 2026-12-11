# Pre-entry gate: Wrapped SOL (SOL)

**VERDICT: PASS** — Entry is defensible on the evidence below. Score 92/100.

- Token: `So11111111111111111111111111111111111111112` (Solana)
- As of: 2026-12-10 05:58 UTC · Mode: fixtures (wsol, captured 2026-12-10T05:58:05.457249+00:00) · Data: CoinGecko API + Solana RPC

## Score breakdown

| Component | Points | Why |
|---|---|---|
| Liquidity depth | 25/25 | main-pool reserve; thin liquidity means your exit moves the price |
| Holder concentration | 16/20 | largest non-LP holder share; one wallet should not control the float |
| Authority safety | 20/20 | mint + freeze authority renounced on-chain scores full marks (Solana RPC; CoinGecko index only when chain check is unavailable) |
| GT Score | 15/15 | CoinGecko/GeckoTerminal composite trust score |
| Pool age | 10/10 | time the main pool has survived |
| Volume & volatility | 6/10 | 24h volume vs liquidity (5) + widest daily range in window (5) |
| **Total** | **92/100** | |

## Evidence (every figure sourced)

| Figure | Value | Source |
|---|---|---|
| Price (USD) | $61.16 | `onchain/simple/networks/solana/token_price/So11111111111111111111111111111111111111112 → data.attributes.token_prices[So11111111111111111111111111111111111111112]` |
| Market cap | $853,383,167 | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112 → data.attributes.market_cap_usd` |
| Fully diluted valuation | $853,272,224 | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112 → data.attributes.fdv_usd` |
| Main pool (token as base) | SOL / USDC | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools → largest data[].attributes.reserve_in_usd with base_token = token` |
| Pool liquidity (reserve) | $14,621,145 | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools → data[].attributes.reserve_in_usd (main pool)` |
| Pool volume, 24h | $91,139,125 | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools → data[].attributes.volume_usd.h24 (main pool)` |
| Price change, 24h | 1.96% | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools → data[].attributes.price_change_percentage.h24 (main pool)` |
| Main pool age | 223.2 days | `derived: as-of time minus onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/pools → data[].attributes.pool_created_at (2026-05-01T00:00:06Z)` |
| GT Score | 89.61 | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info → data.attributes.gt_score` |
| GT verified | True | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info → data.attributes.gt_verified` |
| Mint authority | no | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info → data.attributes.mint_authority ('no' = renounced)` |
| Freeze authority | no | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info → data.attributes.freeze_authority ('no' = renounced)` |
| Holder count | 3,913,734 | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info → data.attributes.holders.count` |
| Top-10 holder share | 59.48% | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info → data.attributes.holders.distribution_percentage.top_10` |
| Largest non-LP holder share | 9.05% | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders → data.attributes.holders[0].percentage excluding label 'LP' (10 holders returned)` |
| LP-labeled holder share (in top list) | 31.61% | `derived: sum of onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/top_holders → holders[].percentage where label = 'LP'` |
| Developer holding share | not reported | `onchain/networks/solana/tokens/So11111111111111111111111111111111111111112/info → data.attributes.developer_holding_percentage` |
| Daily candles available | 30 days | `onchain/networks/solana/pools/Czfq3xZZDmsdGdUyrNLtRhGc47cXcZtLG4crryfu44zE/ohlcv/day → data.attributes.ohlcv_list length` |
| Widest daily range (window) | 30.67% | `derived: max (high-low)/close across ohlcv_list rows` |
| Volume trend (recent 3d vs prior avg) | 0.58x | `derived: mean volume of newest 3 ohlcv_list rows / mean of the rest` |
| 24h volume / liquidity | 6.23x | `derived: volume_h24_usd / liquidity_usd (both from main pool)` |
| Estimated exit impact, $100 | 0.00% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Estimated exit impact, $500 | 0.01% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Estimated exit impact, $1,000 | 0.01% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Max exit at ≤2% impact (model) | $149,195.36 | `derived: constant-product model, X = 0.02/0.98 × reserve/2 on main-pool reserve_in_usd (estimate, not a live quote)` |
| Chain verification status | partial | `Solana RPC getAccountInfo + holder calls` |
| Token program (on-chain) | SPL Token | `Solana RPC getAccountInfo → result.value.owner (TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA)` |
| Mint authority (on-chain) | renounced (null on-chain) | `Solana RPC getAccountInfo → result.value.data.parsed.info.mintAuthority` |
| Freeze authority (on-chain) | renounced (null on-chain) | `Solana RPC getAccountInfo → result.value.data.parsed.info.freezeAuthority` |
| Decimals (on-chain) | 9 | `Solana RPC getAccountInfo → result.value.data.parsed.info.decimals` |
| Supply (on-chain, UI units) | 0 | `derived: Solana RPC getAccountInfo → info.supply / 10^decimals` |
| Token-2022 extensions | none | `Solana RPC getAccountInfo → result.value.data.parsed.info.extensions[].extension` |
| Permanent delegate (Token-2022) | none | `Solana RPC getAccountInfo → info.extensions[permanentDelegate].state.delegate` |
| Transfer hook (Token-2022) | no transfer hook extension | `Solana RPC getAccountInfo → info.extensions[transferHook].state.programId` |
| Transfer fee (Token-2022) | no transfer fee extension | `Solana RPC getAccountInfo → info.extensions[transferFeeConfig].state.newerTransferFee.transferFeeBasisPoints` |
| Default account state (Token-2022) | no default-state extension | `Solana RPC getAccountInfo → info.extensions[defaultAccountState].state.accountState` |
| Pausable (Token-2022) | no | `Solana RPC getAccountInfo → info.extensions[pausableConfig]` |
| Largest holder share (on-chain) | chain check unavailable | `Solana RPC: holder calls unavailable (see Data gaps)` |
| Top-10 holder share (on-chain) | chain check unavailable | `Solana RPC: holder calls unavailable (see Data gaps)` |
| Nonzero token accounts (on-chain) | chain check unavailable | `Solana RPC: holder calls unavailable (see Data gaps)` |
| Chain holder method | chain check unavailable | `Solana RPC: holder calls unavailable (see Data gaps)` |

## Chain verification (Solana RPC, direct)

- Program: SPL Token (`TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA`)
- Mint authority: renounced (null on-chain) · Freeze authority: renounced (null on-chain)
- Token-2022 extensions: none
- Holder cross-check: chain check unavailable (public RPC throttled the holder calls) — CoinGecko holder data stands alone, named as a gap
- Cross-check: CoinGecko index and chain agree on mint/freeze authorities (holder cross-check unavailable, see above)

## Exit reality check (estimated)

Estimated exit impact (constant-product model on pool reserves — an estimate, not a live quote; concentrated-liquidity pools will differ):

| Exit size | Estimated price impact |
|---|---|
| $100 | 0.00% |
| $500 | 0.01% |
| $1,000 | 0.01% |

Max exit at ≤2% impact (model): $149,195.36. A $500 exit impact above 15% caps the verdict at CAUTION.

## Risks

- Top-10 holders control 59.5% of supply (per CoinGecko (includes LP wallets where labeled)).

## Comparables (screened Solana pools, good GT Score, by 24h volume)

| Pool | Liquidity | 24h volume | 24h change |
|---|---|---|---|
| SOL / USDC (Czfq3x…) | $14,615,722 | $91,150,637 | 1.95% |
| USDT / USDC (23XoPQ…) | $1,086,086 | $22,857,484 | 0.12% |
| cbBTC / USDC (HxA6SK…) | $2,898,780 | $15,282,000 | 2.02% |
| WETH / SOL (HktfL7…) | $3,643,605 | $13,874,203 | 3.99% |
| MU / USDC (13MEx6…) | $3,453,535 | $11,137,886 | 11.16% |

Source: `onchain/pools/megafilter?networks=solana&checks=good_gt_score&sort=h24_volume_usd_desc → data[].attributes (pools under 7 days old excluded; deduped by base token, largest pool kept; SOL/USDC/USDT majors excluded unless the gated token is one)`

## What would change this verdict

This PASS holds while the evidence holds. It would drop to CAUTION or FAIL on: liquidity falling under $250k (now $14,621,145); the largest non-LP holder rising above 20% (now 9.05%); mint or freeze authority being re-enabled; a Token-2022 permanent delegate or transfer hook being armed; the $500 exit impact rising above 15% (now 0.01%).

## Rubric

```
Scoring (100 points, published in RUBRIC.md):
- Liquidity depth (25): main-pool reserve >= $1M = 25, >= $250k = 20, >= $50k = 14, >= $10k = 8, >= $2.5k = 3.
- Holder concentration (20): largest non-LP holder <= 5% = 20, <= 10% = 16, <= 20% = 10, <= 35% = 5. Missing data = 0.
- Authority safety (20): mint and freeze both renounced = 20, one active = 8, both active = 0. Authorities are chain-verified via Solana RPC getAccountInfo; the CoinGecko index is used only when the chain check is unavailable, and any disagreement is named with the chain winning.
- GT Score (15): >= 80 = 15, >= 60 = 11, >= 40 = 7, >= 20 = 3.
- Pool age (10): >= 180d = 10, >= 90d = 8, >= 30d = 6, >= 7d = 4, >= 1d = 2.
- Volume & volatility (10): 24h volume/liquidity >= 1x = 5, >= 0.3x = 4, >= 0.1x = 3, >= 0.02x = 1; widest daily range <= 10% = 5, <= 25% = 3, <= 50% = 1.
Verdict: >= 70 PASS, 45-69 CAUTION, < 45 FAIL.
Hard FAIL (overrides score): liquidity < $2,500; mint authority active + liquidity < $50k; largest non-LP holder > 50% (or, with no labeled holder data, largest on-chain account > 50%); pool < 1 day old + liquidity < $10k; GT Score < 20 + liquidity < $10k; Token-2022 permanent delegate set or transfer-hook program set (chain-verified); Token-2022 default account state frozen (chain-verified).
Verdict caps: estimated $500 exit impact > 15% (constant-product model on pool reserves — an estimate, not a live quote) caps the verdict at CAUTION; a Token-2022 transfer fee >= 10% also caps at CAUTION.
Missing data scores 0 and is named as a risk — the gate never guesses a number.
```

## Data gaps

- chain: getTokenLargestAccounts: getTokenLargestAccounts: capture recorded status error (getTokenLargestAccounts: unavailable after 3 attempts (RemoteDisconnected: Remote end closed connection without response))
- chain: getProgramAccounts fallback: getProgramAccounts: capture recorded status error (getProgramAccounts: unavailable after 3 attempts (TimeoutError: The read operation timed out))

---
Data by CoinGecko API and Solana RPC (public endpoint). Scores, verdicts and exit-impact estimates are computed by this gate, not CoinGecko fields. This gate is a risk screen, not financial advice; it never invents a number — missing data is shown as 'not reported' and scored 0.
