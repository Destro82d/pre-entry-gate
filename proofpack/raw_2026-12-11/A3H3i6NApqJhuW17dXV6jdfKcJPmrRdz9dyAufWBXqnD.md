# Pre-entry gate: bob (bob)

**VERDICT: FAIL** — Do not enter. Score 44/100.

- Token: `A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD` (Solana)
- As of: 2026-12-11 04:30 UTC · Mode: live · Data: CoinGecko API + Solana RPC

## Score breakdown

| Component | Points | Why |
|---|---|---|
| Liquidity depth | 8/25 | main-pool reserve; thin liquidity means your exit moves the price |
| Holder concentration | 0/20 | largest non-LP holder share; one wallet should not control the float |
| Authority safety | 20/20 | mint + freeze authority renounced on-chain scores full marks (Solana RPC; CoinGecko index only when chain check is unavailable) |
| GT Score | 11/15 | CoinGecko/GeckoTerminal composite trust score |
| Pool age | 0/10 | time the main pool has survived |
| Volume & volatility | 5/10 | 24h volume vs liquidity (5) + widest daily range in window (5) |
| **Total** | **44/100** | |

## Evidence (every figure sourced)

| Figure | Value | Source |
|---|---|---|
| Price (USD) | $0.00013699 | `onchain/simple/networks/solana/token_price/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD → data.attributes.token_prices[A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD]` |
| Market cap | not reported | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD → data.attributes.market_cap_usd` |
| Fully diluted valuation | $133,958.02 | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD → data.attributes.fdv_usd` |
| Main pool (token as base) | bob / SOL | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/pools → largest data[].attributes.reserve_in_usd with base_token = token` |
| Pool liquidity (reserve) | $26,428.45 | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/pools → data[].attributes.reserve_in_usd (main pool)` |
| Pool volume, 24h | $2,334,930 | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/pools → data[].attributes.volume_usd.h24 (main pool)` |
| Price change, 24h | 495.64% | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/pools → data[].attributes.price_change_percentage.h24 (main pool)` |
| Main pool age | 12.0 hours | `derived: as-of time minus onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/pools → data[].attributes.pool_created_at (2026-12-10T16:28:18Z)` |
| GT Score | 62.6 | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/info → data.attributes.gt_score` |
| GT verified | False | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/info → data.attributes.gt_verified` |
| Mint authority | no | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/info → data.attributes.mint_authority ('no' = renounced)` |
| Freeze authority | no | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/info → data.attributes.freeze_authority ('no' = renounced)` |
| Holder count | not reported | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/info → data.attributes.holders.count` |
| Top-10 holder share | not reported | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/info → data.attributes.holders.distribution_percentage.top_10` |
| Largest non-LP holder share | not reported | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/top_holders → data.attributes.holders[0].percentage excluding label 'LP' (0 holders returned)` |
| LP-labeled holder share (in top list) | not reported | `derived: sum of onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/top_holders → holders[].percentage where label = 'LP'` |
| Developer holding share | 0.00% | `onchain/networks/solana/tokens/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD/info → data.attributes.developer_holding_percentage` |
| Daily candles available | 2 days | `onchain/networks/solana/pools/AhmnZve8AngAptHaQUxbxzKh47LnBGrUfY8WZS5MoT1G/ohlcv/day → data.attributes.ohlcv_list length` |
| Widest daily range (window) | 307.69% | `derived: max (high-low)/close across ohlcv_list rows` |
| Volume trend (recent 3d vs prior avg) | not reported | `derived: mean volume of newest 3 ohlcv_list rows / mean of the rest` |
| 24h volume / liquidity | 88.35x | `derived: volume_h24_usd / liquidity_usd (both from main pool)` |
| Estimated exit impact, $100 | 0.75% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Estimated exit impact, $500 | 3.65% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Estimated exit impact, $1,000 | 7.04% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Max exit at ≤2% impact (model) | $269.68 | `derived: constant-product model, X = 0.02/0.98 × reserve/2 on main-pool reserve_in_usd (estimate, not a live quote)` |
| Chain verification status | ok | `Solana RPC getAccountInfo + holder calls` |
| Token program (on-chain) | Token-2022 | `Solana RPC getAccountInfo → result.value.owner (TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb)` |
| Mint authority (on-chain) | renounced (null on-chain) | `Solana RPC getAccountInfo → result.value.data.parsed.info.mintAuthority` |
| Freeze authority (on-chain) | renounced (null on-chain) | `Solana RPC getAccountInfo → result.value.data.parsed.info.freezeAuthority` |
| Decimals (on-chain) | 6 | `Solana RPC getAccountInfo → result.value.data.parsed.info.decimals` |
| Supply (on-chain, UI units) | 9.672e+08 | `derived: Solana RPC getAccountInfo → info.supply / 10^decimals` |
| Token-2022 extensions | metadataPointer, tokenMetadata | `Solana RPC getAccountInfo → result.value.data.parsed.info.extensions[].extension` |
| Permanent delegate (Token-2022) | none | `Solana RPC getAccountInfo → info.extensions[permanentDelegate].state.delegate` |
| Transfer hook (Token-2022) | no transfer hook extension | `Solana RPC getAccountInfo → info.extensions[transferHook].state.programId` |
| Transfer fee (Token-2022) | no transfer fee extension | `Solana RPC getAccountInfo → info.extensions[transferFeeConfig].state.newerTransferFee.transferFeeBasisPoints` |
| Default account state (Token-2022) | no default-state extension | `Solana RPC getAccountInfo → info.extensions[defaultAccountState].state.accountState` |
| Pausable (Token-2022) | no | `Solana RPC getAccountInfo → info.extensions[pausableConfig]` |
| Largest holder share (on-chain) | 10.25% | `Solana RPC getProgramAccounts (mint memcmp, amount slice) → account amounts / mint supply` |
| Top-10 holder share (on-chain) | 33.60% | `Solana RPC getProgramAccounts (mint memcmp, amount slice) → account amounts / mint supply` |
| Nonzero token accounts (on-chain) | 2,206 | `Solana RPC getProgramAccounts (mint memcmp, amount slice) → account amounts / mint supply` |
| Chain holder method | getProgramAccounts | `Solana RPC getProgramAccounts` |

## Chain verification (Solana RPC, direct)

- Program: Token-2022 (`TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb`)
- Mint authority: renounced (null on-chain) · Freeze authority: renounced (null on-chain)
- Token-2022 extensions: metadataPointer, tokenMetadata
- Largest on-chain account: 10.25% of supply · top-10: 33.60% · 2,206 nonzero accounts (via getProgramAccounts; includes pool vaults)
- Cross-check: CoinGecko reports no holder data; chain shows 2,206 nonzero token accounts.

## Exit reality check (estimated)

Estimated exit impact (constant-product model on pool reserves — an estimate, not a live quote; concentrated-liquidity pools will differ):

| Exit size | Estimated price impact |
|---|---|
| $100 | 0.75% |
| $500 | 3.65% |
| $1,000 | 7.04% |

Max exit at ≤2% impact (model): $269.68. A $500 exit impact above 15% caps the verdict at CAUTION.

## Risks

- Liquidity under $50k — slippage and exit risk are high.
- Holder concentration unknown — top-holder data missing, scored 0.
- Holder count not reported by the API for this token.
- Main pool is only 0.5 days old — unproven, rug window wide open.
- Widest daily range 307.7% — violent intraday swings.
- Price moved 495.6% in 24h — chasing momentum here is buying someone else's exit.

## Comparables (screened Solana pools, good GT Score, by 24h volume)

| Pool | Liquidity | 24h volume | 24h change |
|---|---|---|---|
| cbBTC / USDC (HxA6SK…) | $2,849,934 | $10,717,164 | -3.67% |
| WBTC / SOL (B5EwJV…) | $1,448,825 | $8,874,666 | -3.81% |
| PYUSD / USDC (9tXiuR…) | $15,841,766 | $7,357,883 | -0.05% |
| WETH / SOL (HktfL7…) | $3,530,778 | $6,296,382 | -1.89% |
| SKHY / USDC (DPAU7w…) | $1,872,298 | $4,985,104 | -8.39% |

Source: `onchain/pools/megafilter?networks=solana&checks=good_gt_score&sort=h24_volume_usd_desc → data[].attributes (pools under 7 days old excluded; deduped by base token, largest pool kept; SOL/USDC/USDT majors excluded unless the gated token is one)`

## What would change this verdict

The weakest components are Holder concentration (0/20), Pool age (0/10). Material improvement there — verified on fresh fetched data, not promises — is what moves this verdict up.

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

- chain: getTokenLargestAccounts: getTokenLargestAccounts: unavailable after 3 attempts (HTTPError: HTTP Error 429: Too Many Requests)

---
Data by CoinGecko API and Solana RPC (public endpoint). Scores, verdicts and exit-impact estimates are computed by this gate, not CoinGecko fields. This gate is a risk screen, not financial advice; it never invents a number — missing data is shown as 'not reported' and scored 0.
