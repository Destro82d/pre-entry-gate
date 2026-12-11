# Pre-entry gate: Funny Money (FUNNY)

**VERDICT: CAUTION** — Enter only with eyes open on the named risks. Score 60/100.

- Token: `GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump` (Solana)
- As of: 2026-12-10 06:03 UTC · Mode: fixtures (funny, captured 2026-12-10T06:03:04.858579+00:00) · Data: CoinGecko API + Solana RPC

## Score breakdown

| Component | Points | Why |
|---|---|---|
| Liquidity depth | 8/25 | main-pool reserve; thin liquidity means your exit moves the price |
| Holder concentration | 16/20 | largest non-LP holder share; one wallet should not control the float |
| Authority safety | 20/20 | mint + freeze authority renounced on-chain scores full marks (Solana RPC; CoinGecko index only when chain check is unavailable) |
| GT Score | 7/15 | CoinGecko/GeckoTerminal composite trust score |
| Pool age | 4/10 | time the main pool has survived |
| Volume & volatility | 5/10 | 24h volume vs liquidity (5) + widest daily range in window (5) |
| **Total** | **60/100** | |

## Evidence (every figure sourced)

| Figure | Value | Source |
|---|---|---|
| Price (USD) | $0.0003924 | `onchain/simple/networks/solana/token_price/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump → data.attributes.token_prices[GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump]` |
| Market cap | $378,761.04 | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump → data.attributes.market_cap_usd` |
| Fully diluted valuation | $378,761.04 | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump → data.attributes.fdv_usd` |
| Main pool (token as base) | FUNNY / SOL | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/pools → largest data[].attributes.reserve_in_usd with base_token = token` |
| Pool liquidity (reserve) | $40,749.46 | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/pools → data[].attributes.reserve_in_usd (main pool)` |
| Pool volume, 24h | $46,362.88 | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/pools → data[].attributes.volume_usd.h24 (main pool)` |
| Price change, 24h | 9.31% | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/pools → data[].attributes.price_change_percentage.h24 (main pool)` |
| Main pool age | 8.6 days | `derived: as-of time minus onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/pools → data[].attributes.pool_created_at (2026-12-01T14:40:19Z)` |
| GT Score | 58.23 | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/info → data.attributes.gt_score` |
| GT verified | True | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/info → data.attributes.gt_verified` |
| Mint authority | no | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/info → data.attributes.mint_authority ('no' = renounced)` |
| Freeze authority | no | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/info → data.attributes.freeze_authority ('no' = renounced)` |
| Holder count | 442 | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/info → data.attributes.holders.count` |
| Top-10 holder share | 34.90% | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/info → data.attributes.holders.distribution_percentage.top_10` |
| Largest non-LP holder share | 5.64% | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/top_holders → data.attributes.holders[0].percentage excluding label 'LP' (10 holders returned)` |
| LP-labeled holder share (in top list) | 5.77% | `derived: sum of onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/top_holders → holders[].percentage where label = 'LP'` |
| Developer holding share | 0.00% | `onchain/networks/solana/tokens/GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump/info → data.attributes.developer_holding_percentage` |
| Daily candles available | 10 days | `onchain/networks/solana/pools/DNbigxWkHfPoV3e2VXgdAFD1vNHu1tkhNB7qBxYAUFgc/ohlcv/day → data.attributes.ohlcv_list length` |
| Widest daily range (window) | 151.79% | `derived: max (high-low)/close across ohlcv_list rows` |
| Volume trend (recent 3d vs prior avg) | 0.66x | `derived: mean volume of newest 3 ohlcv_list rows / mean of the rest` |
| 24h volume / liquidity | 1.14x | `derived: volume_h24_usd / liquidity_usd (both from main pool)` |
| Estimated exit impact, $100 | 0.49% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Estimated exit impact, $500 | 2.40% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Estimated exit impact, $1,000 | 4.68% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Max exit at ≤2% impact (model) | $415.81 | `derived: constant-product model, X = 0.02/0.98 × reserve/2 on main-pool reserve_in_usd (estimate, not a live quote)` |
| Chain verification status | ok | `Solana RPC getAccountInfo + holder calls` |
| Token program (on-chain) | Token-2022 | `Solana RPC getAccountInfo → result.value.owner (TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb)` |
| Mint authority (on-chain) | renounced (null on-chain) | `Solana RPC getAccountInfo → result.value.data.parsed.info.mintAuthority` |
| Freeze authority (on-chain) | renounced (null on-chain) | `Solana RPC getAccountInfo → result.value.data.parsed.info.freezeAuthority` |
| Decimals (on-chain) | 6 | `Solana RPC getAccountInfo → result.value.data.parsed.info.decimals` |
| Supply (on-chain, UI units) | 9.652e+08 | `derived: Solana RPC getAccountInfo → info.supply / 10^decimals` |
| Token-2022 extensions | metadataPointer, tokenMetadata | `Solana RPC getAccountInfo → result.value.data.parsed.info.extensions[].extension` |
| Permanent delegate (Token-2022) | none | `Solana RPC getAccountInfo → info.extensions[permanentDelegate].state.delegate` |
| Transfer hook (Token-2022) | no transfer hook extension | `Solana RPC getAccountInfo → info.extensions[transferHook].state.programId` |
| Transfer fee (Token-2022) | no transfer fee extension | `Solana RPC getAccountInfo → info.extensions[transferFeeConfig].state.newerTransferFee.transferFeeBasisPoints` |
| Default account state (Token-2022) | no default-state extension | `Solana RPC getAccountInfo → info.extensions[defaultAccountState].state.accountState` |
| Pausable (Token-2022) | no | `Solana RPC getAccountInfo → info.extensions[pausableConfig]` |
| Largest holder share (on-chain) | 5.56% | `Solana RPC getProgramAccounts (mint memcmp, amount slice) → account amounts / mint supply` |
| Top-10 holder share (on-chain) | 34.10% | `Solana RPC getProgramAccounts (mint memcmp, amount slice) → account amounts / mint supply` |
| Nonzero token accounts (on-chain) | 471 | `Solana RPC getProgramAccounts (mint memcmp, amount slice) → account amounts / mint supply` |
| Chain holder method | getProgramAccounts | `Solana RPC getProgramAccounts` |

## Chain verification (Solana RPC, direct)

- Program: Token-2022 (`TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb`)
- Mint authority: renounced (null on-chain) · Freeze authority: renounced (null on-chain)
- Token-2022 extensions: metadataPointer, tokenMetadata
- Largest on-chain account: 5.56% of supply · top-10: 34.10% · 471 nonzero accounts (via getProgramAccounts; includes pool vaults)
- Cross-check: CoinGecko index and chain agree on authorities and holder concentration (within 10 points on top-10 share)

## Exit reality check (estimated)

Estimated exit impact (constant-product model on pool reserves — an estimate, not a live quote; concentrated-liquidity pools will differ):

| Exit size | Estimated price impact |
|---|---|
| $100 | 0.49% |
| $500 | 2.40% |
| $1,000 | 4.68% |

Max exit at ≤2% impact (model): $415.81. A $500 exit impact above 15% caps the verdict at CAUTION.

## Risks

- Liquidity under $50k — slippage and exit risk are high.
- Widest daily range 151.8% — violent intraday swings.

## Comparables (screened Solana pools, good GT Score, by 24h volume)

| Pool | Liquidity | 24h volume | 24h change |
|---|---|---|---|
| cbBTC / USDC (HxA6SK…) | $2,898,780 | $15,282,000 | 2.02% |
| WETH / SOL (HktfL7…) | $3,643,605 | $13,874,203 | 3.99% |
| MU / USDC (13MEx6…) | $3,453,535 | $11,137,886 | 11.16% |
| SKHY / USDC (DPAU7w…) | $2,005,524 | $11,018,570 | 3.85% |
| WBTC / SOL (B5EwJV…) | $1,271,152 | $9,625,481 | 1.96% |

Source: `onchain/pools/megafilter?networks=solana&checks=good_gt_score&sort=h24_volume_usd_desc → data[].attributes (pools under 7 days old excluded; deduped by base token, largest pool kept; SOL/USDC/USDT majors excluded unless the gated token is one)`

## Wallet context (read-only)

**Your exposure: $21,045.37 (66.63% of the wallet)** in this token — the full amount is gone if it goes to zero, whatever the verdict. Unrealized PnL on this position: $14,833.86 — at risk with it.

| Figure | Value | Source |
|---|---|---|
| Wallet total value (priced holdings) | $10,540.66 | `onchain/wallets/4YsjqttH2XRzeniQviMLJHHcZaBiP1SxsnaJ88VxY4qj/balances?networks=solana → data.attributes.total_value_usd` |
| Wallet holdings count | 10 | `onchain/wallets/4YsjqttH2XRzeniQviMLJHHcZaBiP1SxsnaJ88VxY4qj/balances?networks=solana → data.attributes.total_holdings` |
| Wallet realized PnL (all tokens) | $30,467.17 | `onchain/wallets/4YsjqttH2XRzeniQviMLJHHcZaBiP1SxsnaJ88VxY4qj/pnl?networks=solana → data.attributes.total_realized_pnl_usd` |
| Wallet unrealized PnL (all tokens) | $7,861.01 | `onchain/wallets/4YsjqttH2XRzeniQviMLJHHcZaBiP1SxsnaJ88VxY4qj/pnl?networks=solana → data.attributes.total_unrealized_pnl_usd` |
| Wallet balance of FUNNY | 53,632,630.84 FUNNY | `onchain/wallets/4YsjqttH2XRzeniQviMLJHHcZaBiP1SxsnaJ88VxY4qj/balances?networks=solana → data.attributes.balances[address=GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump].balance` |
| Wallet position value in FUNNY | $21,045.37 | `computed: balances[address=GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump].balance x token price_usd (API value_usd not reported for this holding)` |
| Exposure if FUNNY goes to zero | $21,045.37 | `position value above — the full amount is at risk if the token fails` |
| Exposure share of wallet | 66.63% | `computed: position value / (priced wallet total + position value)` |
| Realized PnL on FUNNY | $899.92 | `onchain/wallets/4YsjqttH2XRzeniQviMLJHHcZaBiP1SxsnaJ88VxY4qj/pnl?networks=solana → data.attributes.token_stats[address=GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump].realized_pnl_usd` |
| Unrealized PnL on FUNNY | $14,833.86 | `onchain/wallets/4YsjqttH2XRzeniQviMLJHHcZaBiP1SxsnaJ88VxY4qj/pnl?networks=solana → data.attributes.token_stats[address=GVzhPxhxLNBvV7jQJBBa5RvzGexxm6PxcE2NGohLpump].unrealized_pnl_usd` |

## What would change this verdict

The weakest components are Liquidity depth (8/25), Pool age (4/10). Material improvement there — verified on fresh fetched data, not promises — is what moves this verdict up.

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

- chain: getTokenLargestAccounts: getTokenLargestAccounts: capture recorded status error (getTokenLargestAccounts: unavailable after 3 attempts (HTTPError: HTTP Error 429: Too Many Requests))

---
Data by CoinGecko API and Solana RPC (public endpoint). Scores, verdicts and exit-impact estimates are computed by this gate, not CoinGecko fields. This gate is a risk screen, not financial advice; it never invents a number — missing data is shown as 'not reported' and scored 0.
