# Pre-entry gate rubric (published)

Every memo prints this rubric. Scores come only from fetched facts:
CoinGecko API market data plus direct Solana RPC verification. A missing
fact scores 0 for its component and is named as a risk — the gate never
guesses a number.

## Components (100 points)

| Component | Max | Bands |
|---|---|---|
| Liquidity depth (main-pool reserve) | 25 | ≥ $1M = 25 · ≥ $250k = 20 · ≥ $50k = 14 · ≥ $10k = 8 · ≥ $2.5k = 3 · below = 0 |
| Holder concentration (largest non-LP holder) | 20 | ≤ 5% = 20 · ≤ 10% = 16 · ≤ 20% = 10 · ≤ 35% = 5 · above or missing = 0 |
| Authority safety | 20 | mint + freeze both renounced = 20 · one active = 8 · both active = 0 |
| GT Score | 15 | ≥ 80 = 15 · ≥ 60 = 11 · ≥ 40 = 7 · ≥ 20 = 3 · below = 0 |
| Pool age (main pool) | 10 | ≥ 180d = 10 · ≥ 90d = 8 · ≥ 30d = 6 · ≥ 7d = 4 · ≥ 1d = 2 · below = 0 |
| Volume & volatility | 10 | 24h volume/liquidity ≥ 1x = 5, ≥ 0.3x = 4, ≥ 0.1x = 3, ≥ 0.02x = 1; widest daily range ≤ 10% = 5, ≤ 25% = 3, ≤ 50% = 1 |

## Verdict

- **PASS** — score ≥ 70 and no hard FAIL. Entry is defensible; position sizing is still your call.
- **CAUTION** — score 45–69. Enter only with eyes open on the named risks.
- **FAIL** — score < 45, or any hard FAIL below. Do not enter.

## Hard FAIL rules (override the score)

1. Liquidity < $2,500 — no safe exit.
2. Mint authority active **and** liquidity < $50k — supply can be inflated into a thin pool.
3. Largest non-LP holder > 50% — single-wallet dump risk. With no labeled holder
   data, the largest on-chain account > 50% triggers this instead (chain-verified).
4. Pool < 1 day old **and** liquidity < $10k — classic rug setup.
5. GT Score < 20 **and** liquidity < $10k — every trust signal fails at once.
6. Token-2022 **permanent delegate** set, or **transfer-hook program** set
   (chain-verified) — a delegate can move or burn any holder's tokens without
   consent; a hook program runs arbitrary logic on every transfer.
7. Token-2022 **default account state = frozen** (chain-verified) — new holders
   cannot transfer until the authority thaws them.

## Verdict caps (PASS becomes CAUTION)

- Estimated $500 exit impact > 15% (see exit model below).
- Token-2022 transfer fee ≥ 10% — every exit is taxed at that rate.

## Chain verification (Solana RPC)

Authorities, Token-2022 extensions and holder shares are read directly from
the chain (`getAccountInfo`, then `getTokenLargestAccounts`, falling back to
a capped `getProgramAccounts` scan) on the public endpoint
`https://api.mainnet-beta.solana.com`. Chain values outrank the CoinGecko
index; any disagreement is printed in the memo with the chain winning. When
the chain check is unavailable (the public endpoint throttles holder calls
for popular tokens), the memo says so, authorities fall back to the index,
and holder concentration scores from labeled index data alone — named as a
gap, never silently defaulted.

Token-2022 findings that are risks but not hard FAILs: a transfer-hook
extension with no hook program set yet (the authority can arm it later), a
pausable config (the authority can pause all transfers), and any transfer
fee above 0% (named with its rate; ≥ 10% caps the verdict, above).

## Exit-impact model

Estimated exit impact (constant-product model on pool reserves — an
estimate, not a live quote): the pool's USD reserve is treated as split
50/50 by value at spot, so selling tokens worth $X at spot moves the price
by `X / (reserve/2 + X)`. The memo shows $100 / $500 / $1,000 exits and the
largest exit at ≤ 2% impact. Concentrated-liquidity pools will differ from
this model; it is a floor-level reality check on the reserve figure, not a
quote.

## Definitions

- **Main pool**: the largest-reserve pool where the token is the base token
  (`onchain/networks/solana/tokens/{address}/pools`).
- **Liquidity**: that pool's `reserve_in_usd`. Token-level reserve totals are
  not used because they aggregate quote-side reserves across pools.
- **Largest non-LP holder**: first holder in `top_holders` whose label is not
  `LP`, so liquidity-pool wallets do not count as whale control.
- **Widest daily range**: max `(high − low) / close` across the daily OHLCV
  window (up to 30 days) on the main pool.
- **Authority**: chain-verified via `getAccountInfo` parsed mint info
  (`mintAuthority` / `freezeAuthority` null = renounced). CoinGecko reports
  `"no"` when an authority is renounced; the index is used only when the
  chain check is unavailable.

Data: CoinGecko API + Solana RPC (see README "How CoinGecko API is used"
and "How Solana is used"). Scores, verdicts and exit-impact estimates are
computed by this gate, not CoinGecko fields.
