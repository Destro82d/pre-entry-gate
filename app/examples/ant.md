# Pre-entry gate: Anthropic - Backpack Securities (ANT)

**VERDICT: FAIL** — Do not enter. Score 58/100.

- Token: `ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe` (Solana)
- As of: 2026-12-10 05:59 UTC · Mode: fixtures (ant, captured 2026-12-10T05:59:15.399365+00:00) · Data: CoinGecko API + Solana RPC

## Hard FAIL triggers

- Token-2022 permanent delegate 2cVYpagTt7ZGc3mmTXBa7fAznUtx5DUu6aCq8uVDaf4a can move or burn any holder's tokens without consent (chain-verified).

## Score breakdown

| Component | Points | Why |
|---|---|---|
| Liquidity depth | 25/25 | main-pool reserve; thin liquidity means your exit moves the price |
| Holder concentration | 10/20 | largest non-LP holder share; one wallet should not control the float |
| Authority safety | 0/20 | mint + freeze authority renounced on-chain scores full marks (Solana RPC; CoinGecko index only when chain check is unavailable) |
| GT Score | 11/15 | CoinGecko/GeckoTerminal composite trust score |
| Pool age | 4/10 | time the main pool has survived |
| Volume & volatility | 8/10 | 24h volume vs liquidity (5) + widest daily range in window (5) |
| **Total** | **58/100** | |

## Evidence (every figure sourced)

| Figure | Value | Source |
|---|---|---|
| Price (USD) | $118.03 | `onchain/simple/networks/solana/token_price/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe → data.attributes.token_prices[ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe]` |
| Market cap | not reported | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe → data.attributes.market_cap_usd` |
| Fully diluted valuation | $5,736,892 | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe → data.attributes.fdv_usd` |
| Main pool (token as base) | ANT / USDC | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/pools → largest data[].attributes.reserve_in_usd with base_token = token` |
| Pool liquidity (reserve) | $3,044,441 | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/pools → data[].attributes.reserve_in_usd (main pool)` |
| Pool volume, 24h | $5,876,999 | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/pools → data[].attributes.volume_usd.h24 (main pool)` |
| Price change, 24h | 3.16% | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/pools → data[].attributes.price_change_percentage.h24 (main pool)` |
| Main pool age | 20.5 days | `derived: as-of time minus onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/pools → data[].attributes.pool_created_at (2026-11-19T17:21:55Z)` |
| GT Score | 74.03 | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/info → data.attributes.gt_score` |
| GT verified | False | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/info → data.attributes.gt_verified` |
| Mint authority | yes | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/info → data.attributes.mint_authority ('no' = renounced)` |
| Freeze authority | yes | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/info → data.attributes.freeze_authority ('no' = renounced)` |
| Holder count | 24,194 | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/info → data.attributes.holders.count` |
| Top-10 holder share | 59.04% | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/info → data.attributes.holders.distribution_percentage.top_10` |
| Largest non-LP holder share | 11.37% | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/top_holders → data.attributes.holders[0].percentage excluding label 'LP' (10 holders returned)` |
| LP-labeled holder share (in top list) | 33.22% | `derived: sum of onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/top_holders → holders[].percentage where label = 'LP'` |
| Developer holding share | 0.00% | `onchain/networks/solana/tokens/ANTBTZQ1EUuTxUs3tfeampxdqTWPHmwyJmcWj4xoAyNe/info → data.attributes.developer_holding_percentage` |
| Daily candles available | 22 days | `onchain/networks/solana/pools/4v6geaGFiFfQP9HbrxSLdwFKsda8V7jr99ADYq9NtJV1/ohlcv/day → data.attributes.ohlcv_list length` |
| Widest daily range (window) | 15.95% | `derived: max (high-low)/close across ohlcv_list rows` |
| Volume trend (recent 3d vs prior avg) | 0.65x | `derived: mean volume of newest 3 ohlcv_list rows / mean of the rest` |
| 24h volume / liquidity | 1.93x | `derived: volume_h24_usd / liquidity_usd (both from main pool)` |
| Estimated exit impact, $100 | 0.01% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Estimated exit impact, $500 | 0.03% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Estimated exit impact, $1,000 | 0.07% | `derived: constant-product model impact = X/(reserve/2 + X) on main-pool reserve_in_usd (estimate, not a live quote)` |
| Max exit at ≤2% impact (model) | $31,065.73 | `derived: constant-product model, X = 0.02/0.98 × reserve/2 on main-pool reserve_in_usd (estimate, not a live quote)` |
| Chain verification status | partial | `Solana RPC getAccountInfo + holder calls` |
| Token program (on-chain) | Token-2022 | `Solana RPC getAccountInfo → result.value.owner (TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb)` |
| Mint authority (on-chain) | 3Q4WiKM1tey24y1fbxeoAjxZhNgQkKEiYW6ZqbAwzzPw | `Solana RPC getAccountInfo → result.value.data.parsed.info.mintAuthority` |
| Freeze authority (on-chain) | 2cVYpagTt7ZGc3mmTXBa7fAznUtx5DUu6aCq8uVDaf4a | `Solana RPC getAccountInfo → result.value.data.parsed.info.freezeAuthority` |
| Decimals (on-chain) | 6 | `Solana RPC getAccountInfo → result.value.data.parsed.info.decimals` |
| Supply (on-chain, UI units) | 4.68e+04 | `derived: Solana RPC getAccountInfo → info.supply / 10^decimals` |
| Token-2022 extensions | confidentialTransferMint, defaultAccountState, metadataPointer, pausableConfig, permanentDelegate, scaledUiAmountConfig, tokenMetadata, transferHook | `Solana RPC getAccountInfo → result.value.data.parsed.info.extensions[].extension` |
| Permanent delegate (Token-2022) | 2cVYpagTt7ZGc3mmTXBa7fAznUtx5DUu6aCq8uVDaf4a | `Solana RPC getAccountInfo → info.extensions[permanentDelegate].state.delegate` |
| Transfer hook (Token-2022) | extension present, no hook program set (authority can arm it) | `Solana RPC getAccountInfo → info.extensions[transferHook].state.programId` |
| Transfer fee (Token-2022) | no transfer fee extension | `Solana RPC getAccountInfo → info.extensions[transferFeeConfig].state.newerTransferFee.transferFeeBasisPoints` |
| Default account state (Token-2022) | initialized | `Solana RPC getAccountInfo → info.extensions[defaultAccountState].state.accountState` |
| Pausable (Token-2022) | yes — authority can pause transfers | `Solana RPC getAccountInfo → info.extensions[pausableConfig]` |
| Largest holder share (on-chain) | chain check unavailable | `Solana RPC: holder calls unavailable (see Data gaps)` |
| Top-10 holder share (on-chain) | chain check unavailable | `Solana RPC: holder calls unavailable (see Data gaps)` |
| Nonzero token accounts (on-chain) | chain check unavailable | `Solana RPC: holder calls unavailable (see Data gaps)` |
| Chain holder method | chain check unavailable | `Solana RPC: holder calls unavailable (see Data gaps)` |

## Chain verification (Solana RPC, direct)

- Program: Token-2022 (`TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb`)
- Mint authority: 3Q4WiKM1tey24y1fbxeoAjxZhNgQkKEiYW6ZqbAwzzPw · Freeze authority: 2cVYpagTt7ZGc3mmTXBa7fAznUtx5DUu6aCq8uVDaf4a
- Token-2022 extensions: confidentialTransferMint, defaultAccountState, metadataPointer, pausableConfig, permanentDelegate, scaledUiAmountConfig, tokenMetadata, transferHook
- Permanent delegate: 2cVYpagTt7ZGc3mmTXBa7fAznUtx5DUu6aCq8uVDaf4a — can move or burn any holder's tokens
- Transfer hook: extension present, no hook program set (authority can arm it)
- Default account state: initialized
- Holder cross-check: chain check unavailable (public RPC throttled the holder calls) — CoinGecko holder data stands alone, named as a gap
- Cross-check: CoinGecko index and chain agree on mint/freeze authorities (holder cross-check unavailable, see above)

## Exit reality check (estimated)

Estimated exit impact (constant-product model on pool reserves — an estimate, not a live quote; concentrated-liquidity pools will differ):

| Exit size | Estimated price impact |
|---|---|
| $100 | 0.01% |
| $500 | 0.03% |
| $1,000 | 0.07% |

Max exit at ≤2% impact (model): $31,065.73. A $500 exit impact above 15% caps the verdict at CAUTION.

## Risks

- Top-10 holders control 59.0% of supply (per CoinGecko (includes LP wallets where labeled)).
- Both mint and freeze authority are active — supply can be inflated and wallets frozen.
- Token-2022 transfer-hook extension present with no hook program set — the authority can arm arbitrary transfer logic later.
- Token-2022 pausable config present — the authority can pause all transfers.

## Comparables (screened Solana pools, good GT Score, by 24h volume)

| Pool | Liquidity | 24h volume | 24h change |
|---|---|---|---|
| cbBTC / USDC (HxA6SK…) | $2,898,780 | $15,282,000 | 2.02% |
| WETH / SOL (HktfL7…) | $3,643,605 | $13,874,203 | 3.99% |
| MU / USDC (13MEx6…) | $3,453,535 | $11,137,886 | 11.16% |
| SKHY / USDC (DPAU7w…) | $2,005,524 | $11,018,570 | 3.85% |
| WBTC / SOL (B5EwJV…) | $1,271,152 | $9,625,481 | 1.96% |

Source: `onchain/pools/megafilter?networks=solana&checks=good_gt_score&sort=h24_volume_usd_desc → data[].attributes (pools under 7 days old excluded; deduped by base token, largest pool kept; SOL/USDC/USDT majors excluded unless the gated token is one)`

## What would change this verdict

This verdict flips only when every hard-FAIL condition clears: Token-2022 permanent delegate 2cVYpagTt7ZGc3mmTXBa7fAznUtx5DUu6aCq8uVDaf4a can move or burn any holder's tokens without consent (chain-verified).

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
- chain: getProgramAccounts fallback: getProgramAccounts: capture recorded status error (getProgramAccounts: response exceeds 8388608 byte scan cap; holder scan too large for the public endpoint)

---
Data by CoinGecko API and Solana RPC (public endpoint). Scores, verdicts and exit-impact estimates are computed by this gate, not CoinGecko fields. This gate is a risk screen, not financial advice; it never invents a number — missing data is shown as 'not reported' and scored 0.
