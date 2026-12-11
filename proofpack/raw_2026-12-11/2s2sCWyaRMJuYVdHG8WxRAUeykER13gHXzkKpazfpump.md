# Pre-entry gate: trianglecoin (triangle)

**VERDICT: FAIL** — Do not enter. Score 25/100.

- Token: `2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump` (Solana)
- As of: 2026-12-11 04:27 UTC · Mode: live · Data: CoinGecko API + Solana RPC

## Hard FAIL triggers

- Liquidity $2,453 is under the $2,500 floor — no safe exit.
- Largest on-chain account holds 94.9% and no labeled holder data clears it — single-wallet dump risk (chain-verified).
- Pool under 1 day old with liquidity under $10k — classic rug setup.
- GT Score 2.1 under 20 with liquidity under $10k — every trust signal fails at once.

## Score breakdown

| Component | Points | Why |
|---|---|---|
| Liquidity depth | 0/25 | main-pool reserve; thin liquidity means your exit moves the price |
| Holder concentration | 0/20 | largest non-LP holder share; one wallet should not control the float |
| Authority safety | 20/20 | mint + freeze authority renounced on-chain scores full marks (Solana RPC; CoinGecko index only when chain check is unavailable) |
| GT Score | 0/15 | CoinGecko/GeckoTerminal composite trust score |
| Pool age | 0/10 | time the main pool has survived |
| Volume & volatility | 5/10 | 24h volume vs liquidity (5) + widest daily range in window (5) |
| **Total** | **25/100** | |

## Evidence (every figure sourced)

| Figure | Value | Source |
|---|---|---|
| Price (USD) | $0.00000333 | `onchain/simple/networks/solana/token_price/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump → data.attributes.token_prices[2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump]` |
| Market cap | not reported | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump → data.attributes.market_cap_usd` |
| Fully diluted valuation | $3,332.93 | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump → data.attributes.fdv_usd` |
| Main pool (token as base) | triangle / NVDAx | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/pools → largest data[].attributes.reserve_in_usd with base_token = token` |
| Pool liquidity (reserve) | $2,453.14 | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/pools → data[].attributes.reserve_in_usd (main pool)` |
| Pool volume, 24h | $2,037.61 | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/pools → data[].attributes.volume_usd.h24 (main pool)` |
| Price change, 24h | -26.13% | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/pools → data[].attributes.price_change_percentage.h24 (main pool)` |
| Main pool age | 0.0 hours | `derived: as-of time minus onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/pools → data[].attributes.pool_created_at (2026-12-11T04:25:16Z)` |
| GT Score | 2.078 | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/info → data.attributes.gt_score` |
| GT verified | False | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/info → data.attributes.gt_verified` |
| Mint authority | not reported | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/info → data.attributes.mint_authority ('no' = renounced)` |
| Freeze authority | not reported | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/info → data.attributes.freeze_authority ('no' = renounced)` |
| Holder count | not reported | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/info → data.attributes.holders.count` |
| Top-10 holder share | not reported | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/info → data.attributes.holders.distribution_percentage.top_10` |
| Largest non-LP holder share | not reported | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/top_holders → data.attributes.holders[0].percentage excluding label 'LP' (0 holders returned)` |
| LP-labeled holder share (in top list) | not reported | `derived: sum of onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/top_holders → holders[].percentage where label = 'LP'` |
| Developer holding share | 0.00% | `onchain/networks/solana/tokens/2s2sCWyaRMJuYVdHG8WxRAUeykER13gHXzkKpazfpump/info → data.attributes.developer_holding_percentage` |
| Daily candles available | 1 day | `onchain/networks/solana/pools/BPs7NXQVPEFHiLY6wPEWUi44kRbVvrd6AB2GaS9j2Zav/ohlcv/day → data.attributes.ohlcv_list length` |
| Widest daily range (window) | 43.07% | `derived: max (high-low)/close across ohlcv_list rows` |
| Volume trend (recent 3d vs prior avg) | not reported | `derived: mean volume of newest 3 ohlcv_list rows / mean of the rest` |
| 24h volume / liquidity | 0.83x | `derived: volume_h24_usd / liquidity_usd (both from main pool)` |
| Estimated exit impact, $100 | 7.54% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Estimated exit impact, $500 | 28.96% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Estimated exit impact, $1,000 | 44.91% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Max exit at ≤2% impact (model) | $25.03 | `derived: constant-product model, X = 0.02/0.98 × reserve/2 on main-pool reserve_in_usd (estimate, not a live quote)` |
| Chain verification status | ok | `Solana RPC getAccountInfo + holder calls` |
| Token program (on-chain) | Token-2022 | `Solana RPC getAccountInfo → result.value.owner (TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb)` |
| Mint authority (on-chain) | renounced (null on-chain) | `Solana RPC getAccountInfo → result.value.data.parsed.info.mintAuthority` |
| Freeze authority (on-chain) | renounced (null on-chain) | `Solana RPC getAccountInfo → result.value.data.parsed.info.freezeAuthority` |
| Decimals (on-chain) | 6 | `Solana RPC getAccountInfo → result.value.data.parsed.info.decimals` |
| Supply (on-chain, UI units) | 1e+09 | `derived: Solana RPC getAccountInfo → info.supply / 10^decimals` |
| Token-2022 extensions | metadataPointer, tokenMetadata | `Solana RPC getAccountInfo → result.value.data.parsed.info.extensions[].extension` |
| Permanent delegate (Token-2022) | none | `Solana RPC getAccountInfo → info.extensions[permanentDelegate].state.delegate` |
| Transfer hook (Token-2022) | no transfer hook extension | `Solana RPC getAccountInfo → info.extensions[transferHook].state.programId` |
| Transfer fee (Token-2022) | no transfer fee extension | `Solana RPC getAccountInfo → info.extensions[transferFeeConfig].state.newerTransferFee.transferFeeBasisPoints` |
| Default account state (Token-2022) | no default-state extension | `Solana RPC getAccountInfo → info.extensions[defaultAccountState].state.accountState` |
| Pausable (Token-2022) | no | `Solana RPC getAccountInfo → info.extensions[pausableConfig]` |
| Largest holder share (on-chain) | 94.93% | `Solana RPC getProgramAccounts (mint memcmp, amount slice) → account amounts / mint supply` |
| Top-10 holder share (on-chain) | 100.00% | `Solana RPC getProgramAccounts (mint memcmp, amount slice) → account amounts / mint supply` |
| Nonzero token accounts (on-chain) | 4 | `Solana RPC getProgramAccounts (mint memcmp, amount slice) → account amounts / mint supply` |
| Chain holder method | getProgramAccounts | `Solana RPC getProgramAccounts` |

## Chain verification (Solana RPC, direct)

- Program: Token-2022 (`TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb`)
- Mint authority: renounced (null on-chain) · Freeze authority: renounced (null on-chain)
- Token-2022 extensions: metadataPointer, tokenMetadata
- Largest on-chain account: 94.93% of supply · top-10: 100.00% · 4 nonzero accounts (via getProgramAccounts; includes pool vaults)
- Cross-check: CoinGecko reports no holder data; chain shows 4 nonzero token accounts.

## Exit reality check (estimated)

Estimated exit impact (constant-product model on pool reserves — an estimate, not a live quote; concentrated-liquidity pools will differ):

| Exit size | Estimated price impact |
|---|---|
| $100 | 7.54% |
| $500 | 28.96% |
| $1,000 | 44.91% |

Max exit at ≤2% impact (model): $25.03. A $500 exit impact above 15% caps the verdict at CAUTION.

## Risks

- Liquidity under $50k — slippage and exit risk are high.
- Holder concentration unknown — top-holder data missing, scored 0.
- Top-10 holders control 100.0% of supply (on-chain).
- Holder count not reported by the API for this token.
- GT Score 2.1 is low — weak pool, transaction, or holder signals.
- Main pool is only 0.0 days old — unproven, rug window wide open.
- Estimated exit impact on a $500 sale is 29.0% (constant-product model on pool reserves) — getting out costs real money.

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

This verdict flips only when every hard-FAIL condition clears: Liquidity $2,453 is under the $2,500 floor — no safe exit. Largest on-chain account holds 94.9% and no labeled holder data clears it — single-wallet dump risk (chain-verified). Pool under 1 day old with liquidity under $10k — classic rug setup. GT Score 2.1 under 20 with liquidity under $10k — every trust signal fails at once.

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
