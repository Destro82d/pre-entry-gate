# Proof pack — the gate vs reality (Dec 11 → Dec 15)


## Methodology

On **2026-12-11 at 10:00 IST** we captured a cohort of fresh Solana tokens
from CoinGecko's `new_pools` and `trending_pools` surfaces
(selection rule, verbatim from the cohort file: "Base-token addresses in API returned order from Solana new_pools (up to 20) then trending_pools (up to 10), deduped across both surfaces with first occurrence winning and the surface recorded; if one surface yielded fewer unique tokens, the shortfall was filled from the other surface in order, and the frozen list was never changed after selection." Final cohort: 20 tokens from `new_pools`, 10 from `trending_pools`, as recorded per row in the cohort file's `surface` field), ran
Pre-Entry Gate on each one, and froze the verdicts, scores, capture-time
main-pool liquidity and capture-time price in
`proofpack/cohort_2026-12-11.json` (raw API responses kept alongside).
Cohort size: 30 tokens. No token was added or removed after selection.
Three tokens originally errored at capture (a gate crash on a holders-field
shape); the bug was fixed the same morning and those three were re-gated
on 2026-12-11 at ~10:35 IST, with baselines from the re-gate run — each is
flagged with a `regated_note` in the cohort file. Selection was unchanged.

On **2026-12-15** we re-fetched each token's price and main-pool liquidity
from CoinGecko and classified outcomes with definitions fixed *before* the
outcomes were known:

- **COLLAPSED** — main-pool liquidity down more than 80% from capture, or
  no pool with this token as base remains, or liquidity is 0.
- **DOWN HARD** — price down 70% or worse from capture (and not COLLAPSED).
- **SURVIVED** — neither of the above.
- **DATA GONE** — the re-fetch itself failed. These tokens are listed by
  name and excluded from the rates; they are never silently dropped.

Grading: FAIL + COLLAPSED/DOWN HARD = **caught**; FAIL + SURVIVED =
**false alarm**; PASS + SURVIVED = **correct**; PASS + COLLAPSED/DOWN HARD
= **miss**, named plainly below. CAUTION verdicts are reported separately
with their outcome split and are never folded into either headline rate.

**Honest caveat:** 30 tokens over four days is a small, short sample. In
this window the PASSes (5/5 survived) and CAUTIONs (3/4 fell hard) pointed
the right way, while the FAIL catch rate was only 5/21 (24%) — most FAILs
were thin-liquidity pools that simply sat frozen and so "survived" by these
definitions. This cannot prove long-run accuracy, and a token that survived
four days can still rug on day five. Treat the rates as measured evidence
with wide error bars, not as a guarantee.

## Results

## Summary

- **FAIL catch rate:** 5/21 (24%) of FAIL verdicts collapsed or fell ≥70%.
- **PASS survival rate:** 5/5 (100%) of PASS verdicts survived.
- **CAUTION (flagged risk, counted separately):** 4 tokens — 3 collapsed/fell hard, 1 survived.
- **Misses (PASS, then collapsed/fell hard):** 0 — none.
- **False alarms (FAIL, then survived):** 16: △coin (△coin), NFSCOIN (NFS), Swarm Superintelligence (SS), La Misery (LaMisery), Pete Hegseth (PETEHEGSETH), trianglecoin (triangle), The Perps Trader (33kryptic), Ratoshi ($RAT), nori (nori), Cats 2027 (Cats2027), Doomed Yeti (DOOYET), Vitalik Quantum Orbit (VITQOR), You guys are getting paid? (GETPAID), open source cat (source), nori (nori), The Perps Trader ($TRADER)
- **DATA GONE (re-fetch failed, excluded from rates):** 0 — none.

## Full results — every cohort token

| Token | Dec 11 verdict | Dec 11 liquidity | Dec 11 price | Dec 15 liquidity | Dec 15 price | Outcome | Gate correct? |
|---|---|---|---|---|---|---|---|
| Freaky ah (kittylick) | FAIL 21/100 | $882.53 | $1.11015e-06 | $41.96 | $4.516e-08 | COLLAPSED | caught |
| △coin (△coin) | FAIL 26/100 | $1,636 | $1.63641e-06 | $1,625 | $1.63641e-06 | SURVIVED | false alarm |
| 돌캉이 jeju dolphin (dolkangi) | FAIL 28/100 | $6,540 | $3.33853e-06 | $8.60406e-06 | $5.69924e-09 | COLLAPSED | caught |
| NFSCOIN (NFS) | FAIL 26/100 | $1,325 | $1.67022e-06 | $1,291 | $1.61667e-06 | SURVIVED | false alarm |
| Swarm Superintelligence (SS) | FAIL 32/100 | $1,309 | $1.65222e-06 | $1,388 | $1.73282e-06 | SURVIVED | false alarm |
| La Misery (LaMisery) | FAIL 22/100 | $1,040 | $1.31211e-06 | $1,033 | $1.31211e-06 | SURVIVED | false alarm |
| Romb Taider (TOMB) | FAIL 28/100 | $979.77 | $1.35454e-06 | $194.39 | $2.36826e-07 | COLLAPSED | caught |
| Pete Hegseth (PETEHEGSETH) | FAIL 27/100 | $1,811 | $1.64229e-06 | $1,798 | $1.69171e-06 | SURVIVED | false alarm |
| trianglecoin (triangle) | FAIL 25/100 | $2,453 | $3.33293e-06 | $2,449 | $3.25914e-06 | SURVIVED | false alarm |
| The Perps Trader (33kryptic) | FAIL 28/100 | $1,426 | $1.66644e-06 | $1,297 | $1.64756e-06 | SURVIVED | false alarm |
| Ratoshi ($RAT) | FAIL 27/100 | $1,294 | $1.65562e-06 | $1,285 | $1.65562e-06 | SURVIVED | false alarm |
| nori (nori) | FAIL 25/100 | $2,468 | $3.11187e-06 | $2,451 | $3.11187e-06 | SURVIVED | false alarm |
| moon cat ($Cat) | FAIL 25/100 | $4.79 | $6.4516e-09 | $2.24 | $5.78662e-10 | DOWN HARD | caught |
| Cats 2027 (Cats2027) | FAIL 25/100 | $1,303 | $1.64339e-06 | $1,282 | $1.60936e-06 | SURVIVED | false alarm |
| Doomed Yeti (DOOYET) | FAIL 24/100 | $5,195 | $6.61467e-06 | $5,160 | $6.61315e-06 | SURVIVED | false alarm |
| Vitalik Quantum Orbit (VITQOR) | FAIL 28/100 | $1,369 | $1.72883e-06 | $1,234 | $1.6426e-06 | SURVIVED | false alarm |
| You guys are getting paid? (GETPAID) | FAIL 28/100 | $19.32 | $2.38419e-08 | $22.11 | $1.06415e-07 | SURVIVED | false alarm |
| open source cat (source) | FAIL 29/100 | $1,294 | $1.63109e-06 | $1,285 | $1.63109e-06 | SURVIVED | false alarm |
| nori (nori) | FAIL 31/100 | $2,526 | $3.18464e-06 | $2,508 | $3.18464e-06 | SURVIVED | false alarm |
| The Perps Trader ($TRADER) | FAIL 26/100 | $1,314 | $1.65764e-06 | $1,305 | $1.65764e-06 | SURVIVED | false alarm |
| TwoStrangers (TWO) | PASS 76/100 | $109,991 | $0.00148722 | $244,067 | $0.00317441 | SURVIVED | correct |
| Quantum Pepe (QEPE) | CAUTION 66/100 | $45,068 | $0.000204509 | $25,256 | $6.0417e-05 | DOWN HARD | flagged risk (CAUTION) |
| bob (bob) | FAIL 44/100 | $26,428 | $0.000136991 | $6,985 | $1.09236e-05 | DOWN HARD | caught |
| Pino (PINO) | PASS 72/100 | $92,528 | $0.00154402 | $97,907 | $0.00176723 | SURVIVED | correct |
| Claudia (CLAUDIA) | PASS 86/100 | $492,809 | $0.0114745 | $467,205 | $0.0106933 | SURVIVED | correct |
| Funny Money (FUNNY) | CAUTION 64/100 | $45,027 | $0.000483968 | $10,512 | $3.10645e-05 | DOWN HARD | flagged risk (CAUTION) |
| パンチ (Punch) | PASS 80/100 | $144,046 | $0.000502321 | $258,472 | $0.00139998 | SURVIVED | correct |
| Justice For Poppy (Poppy) | CAUTION 66/100 | $48,246 | $0.000362457 | $34,946 | $0.000180809 | SURVIVED | flagged risk (CAUTION) |
| STONK (STONK) | PASS 84/100 | $982,925 | $0.0560357 | $911,241 | $0.0535957 | SURVIVED | correct |
| SHRINCS (SHRINCS) | CAUTION 66/100 | $24,204 | $7.27554e-05 | $8,600 | $1.15905e-05 | DOWN HARD | flagged risk (CAUTION) |

Outcome notes (why each token landed where it did):

- **Freaky ah (kittylick)** — COLLAPSED: liquidity -95.2% vs capture
- **△coin (△coin)** — SURVIVED: liquidity -0.7%, price -0.0%
- **돌캉이 jeju dolphin (dolkangi)** — COLLAPSED: liquidity -100.0% vs capture
- **NFSCOIN (NFS)** — SURVIVED: liquidity -2.5%, price -3.2%
- **Swarm Superintelligence (SS)** — SURVIVED: liquidity +6.0%, price +4.9%
- **La Misery (LaMisery)** — SURVIVED: liquidity -0.7%, price -0.0%
- **Romb Taider (TOMB)** — COLLAPSED: liquidity -80.2% vs capture
- **Pete Hegseth (PETEHEGSETH)** — SURVIVED: liquidity -0.7%, price +3.0%
- **trianglecoin (triangle)** — SURVIVED: liquidity -0.2%, price -2.2%
- **The Perps Trader (33kryptic)** — SURVIVED: liquidity -9.0%, price -1.1%
- **Ratoshi ($RAT)** — SURVIVED: liquidity -0.7%, price +0.0%
- **nori (nori)** — SURVIVED: liquidity -0.7%, price +0.0%
- **moon cat ($Cat)** — DOWN HARD: price -91.0% vs capture
- **Cats 2027 (Cats2027)** — SURVIVED: liquidity -1.6%, price -2.1%
- **Doomed Yeti (DOOYET)** — SURVIVED: liquidity -0.7%, price -0.0%
- **Vitalik Quantum Orbit (VITQOR)** — SURVIVED: liquidity -9.9%, price -5.0%
- **You guys are getting paid? (GETPAID)** — SURVIVED: liquidity +14.4%, price +346.3%
- **open source cat (source)** — SURVIVED: liquidity -0.7%, price -0.0%
- **nori (nori)** — SURVIVED: liquidity -0.7%, price +0.0%
- **The Perps Trader ($TRADER)** — SURVIVED: liquidity -0.7%, price -0.0%
- **TwoStrangers (TWO)** — SURVIVED: liquidity +121.9%, price +113.4%
- **Quantum Pepe (QEPE)** — DOWN HARD: price -70.5% vs capture
- **bob (bob)** — DOWN HARD: price -92.0% vs capture
- **Pino (PINO)** — SURVIVED: liquidity +5.8%, price +14.5%
- **Claudia (CLAUDIA)** — SURVIVED: liquidity -5.2%, price -6.8%
- **Funny Money (FUNNY)** — DOWN HARD: price -93.6% vs capture
- **パンチ (Punch)** — SURVIVED: liquidity +79.4%, price +178.7%
- **Justice For Poppy (Poppy)** — SURVIVED: liquidity -27.6%, price -50.1%
- **STONK (STONK)** — SURVIVED: liquidity -7.3%, price -4.4%
- **SHRINCS (SHRINCS)** — DOWN HARD: price -84.1% vs capture

Headline numbers, for the README and submission text:

- FAIL catch rate: 5/21 (24%)
- PASS survival rate: 5/5 (100%)
- CAUTION split: 3 collapsed/fell hard, 1 survived (of 4)
- Misses: 0 — none
- DATA GONE: 0 — none

## Misses, named plainly

No PASS verdict collapsed or fell ≥70% in this window.

- **False alarms (FAIL, then survived):** 16: △coin (△coin), NFSCOIN (NFS), Swarm Superintelligence (SS), La Misery (LaMisery), Pete Hegseth (PETEHEGSETH), trianglecoin (triangle), The Perps Trader (33kryptic), Ratoshi ($RAT), nori (nori), Cats 2027 (Cats2027), Doomed Yeti (DOOYET), Vitalik Quantum Orbit (VITQOR), You guys are getting paid? (GETPAID), open source cat (source), nori (nori), The Perps Trader ($TRADER)

False alarms are part of the honest picture: 16 of 21 FAILs survived by the pre-fixed definitions in this four-day window, most of them thin-liquidity pools whose liquidity and price barely moved. A FAIL here meant "no safe exit / disqualifying risk at capture", not "will collapse within four days" — the 24% catch rate shows that distinction plainly.

## What this proves / what it does not prove

**What it proves:**

- The gate's verdicts were written down *before* the outcomes, and the
  full cohort — catches, false alarms, misses and un-fetchable tokens —
  is published, so the result cannot be cherry-picked after the fact.
- In this window, all 5 PASSes survived (5/5, 100%) and 3 of 4 CAUTIONs
  collapsed or fell hard, while only 5 of 21 FAILs (24%) collapsed or fell
  hard — the other 16 FAILs survived by these definitions. The PASS and
  CAUTION ends pointed the right way in this window; the FAIL catch rate
  is the weak number and is reported as measured, not rounded up.
- Every number in the table can be re-derived: cohort file, raw captures
  and `score_cohort.py` are all in this repo.

**What it does not prove:**

- It does not prove the gate will catch the next rug. Four days and 30
  tokens is a demonstration, not a track record.
- SURVIVED means "did not collapse or fall 70% in four days" — not "safe",
  not "will go up", and not a buy recommendation. A PASS is "entry is
  defensible on the evidence", nothing more.
- Liquidity and price come from CoinGecko's index of on-chain pools; a
  token can look alive in the index while its real exit is worse. The
  gate's exit-impact estimate in each memo is the guard for that, and it
  is a model, not a quote.

Scores and verdicts are computed by Pre-Entry Gate's published rubric,
not CoinGecko fields. Data by CoinGecko API. Not financial advice.
