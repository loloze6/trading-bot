# comparison: the proof's reading (2026-12-10, night build of topic 72)

Specifications: `specs/P1..P4.json`, written and committed (44a512f) before any proof ran, with the card's "Done when".
Results: `proof/P1..P4.json` (each the function's whole output). Venv: `trading-bot/requirements.txt` (pandas 2.3.3).
Data: the live portfolio `trading-bot/portfolios/v8_24coins/portfolio.json` (15 strategies, 24 coins, 3,864 days
2016-01-02 to 2026-08-31, 538 USD, after measured costs). Every result's check: the strategies' parts sum to
`Book.daily()` exactly (largest difference 0.0).

## Summary
Expected outcomes read with `check_expected.py` (the tool ignores `expected` since the addendum below).

| Proof | Expected outcome (written before) | Met | Run time |
|---|---|---|---|
| P1 market regime | the 2026-12-09 table to 0.1 bps, days exactly | **yes** (12 of 12 conditions) | 13.6 s |
| P2 worst falls | fall 1: 001-01 about 26 % of losses on 12 % of positions, 018-05 about 24 % on 15 %; positions exactly, losses within 3 points | **4 of 5 conditions**; the 5th (299 days) was mis-written: see below | 13.2 s |
| P3 expiry, live 15 | E3 mixed: down windows at least 12 of 15 lower, p < 0.05; up not significant | **yes** (E3 met; E1, E2 not) | 12.8 s |
| P4 move kept | down windows before 2022: at least two thirds of strategy-sides above random; from 2022: 40 to 60 % | **yes** | 24.3 s (prices read cold), 16.8 s again |
| Tests | hand-made records, each split, baseline, test; same spec same result; refusals with the allowed list | 43 passed, 0.6 s | |
No specification takes a minute. About 10 s of each run is reading the portfolio's records (`Book`).
**Same specification, same file:** after a code change on an unrelated line, the four proofs were rerun: 4 of 4 files
byte-identical; P4 (random entries, seed 0) rerun a third time: identical.
The cards' whole test suite on this branch: 431 passed, 2 skipped (9 min).

## P1. The market regime check (`runs/MARKET_REGIME_CHECK_RUN.md`)
Portfolio, mean per day (bps), split market trend at the previous close × before / from 2022; baseline holding.
| Market trend | Before 2022 | From 2022 | Days | Episodes | Holding (bps) | The run's market index (bps) |
|---|---|---|---|---|---|---|
| rising | **+16.10** (run +16.1) | **+3.75** (+3.8) | 1,465 / 482 | 17 / 11 | +53.0 / -5.8 | +78.9 / -5.8 |
| choppy | **+11.43** (+11.4) | **+18.90** (+18.9) | 264 / 327 | 14 / 15 | +30.4 / +15.8 | +28.3 / +15.0 |
| falling | **+9.70** (+9.7) | **+3.90** (+3.9) | 445 / 881 | 8 / 14 | +13.1 / -0.5 | +13.6 / -0.4 |
The portfolio's numbers and days reproduce exactly (3,864 days in all). The holding baseline is not the run's market
column: holding is on the portfolio's coin-days (a coin counts from its first record), the run's index on every coin's
data. They differ most before 2022 in rising markets (53 against 79 bps), where coins traded before their records
start. Both are honest definitions; the card says which one `holding` is.

## P2. The worst falls (`runs/WORST_FALLS_RUN.md`, branch measure-worst-falls)
Strategies, share of the losses, split by the portfolio's 5 deepest falls. Fall 1 = 2025-07-23 to 2026-05-17
(depth 17.2 %), the same episode; falls 2-5 the same dates as the run (2022-11, 2017-01, 2016-06, 2017-03).
| Fall 1 | Share of losses | Share of positions | The run (losses / positions) |
|---|---|---|---|
| 001-01.a1.c1 | 24.5 % | **12.0 %** | 26 % / 12 % |
| 018-05.b1 | 22.5 % | **15.0 %** | 24 % / 15 % |
| 031-01.g1.g1.g2.g1.d1 | 14.0 % | 4.1 % | 14 % / 4 % |
| 032-01...d2 | 6.2 % | 30.6 % | 6 % / 31 % |
| 030-03, 031-01.g1.g1.g1.g3 | 0 (gained) | 1.4 %, 1.8 % | 030-03 gained |
- **Positions: exact.** **Losses: 1.5 to 2 points under the run**, inside the 3 points written before, for the reason
  written before: this function counts every coin-day of a strategy; the run counted only coin-days held at the
  previous close (a 1-hour strategy also trades inside a day it starts flat). Check: counting only those coin-days, the
  same observations give **25.9 %, 24.4 %, 14.2 %**, the run's 26 / 24 / 14.
- **The fifth condition failed: "299 days".** Fall 1 has 299 calendar days but 296 days in the portfolio's series (3
  days have no return); `days` counts days with a return, as MARKET_REGIME_CHECK did (296). The expectation was
  mis-copied from the run's table, not a fault of the function; the specification is kept as written.

## P3. The expiry test on the live portfolio's 15 strategies (a new reading)
Strategies (each one's share of the portfolio's day), Sharpe, split by the window's market (holding up or down),
from 2022 against before (other_part), sign test across the 15.
| Kind of window | Windows before / from 2022 | Lower from 2022 | Higher | p (two-sided) |
|---|---|---|---|---|
| down | 7 / 8 | **13** | 2 (026-04, 067-02) | **0.0074** |
| up | 11 / 6 | 10 | 5 | 0.30 |
**E3, mixed, as expected and as on v21:** the live strategies weaken from 2022 in down windows, not significantly in up
windows. Strongest falls in down windows: 001-01 (Sharpe +0.17 → -1.81), 018-05 (-0.02 → -1.12), 077-01 (1.12 →
-0.09), 031-01...d1 (1.22 → 0.08), 092-01 (0.44 → -0.11).
- The windows: the live portfolio's holding classes window 11 (2019-05) as down; v21's `periods.csv` as up (v21:
  6 down / 12 up before 2022). The other 31 agree.
- **v21's numbers (16 of 17, p 0.0003; 11 of 17, p 0.33) are not reproduced: untested.** They measured each strategy
  alone on its own coins (weight 1); this function's subject is a strategy's share of a portfolio file's day, and v21
  is a research version without a portfolio file `Book` reads (coins, multipliers). Reproducing it would need a
  subject "a strategy alone", which the definition does not have.

## P4. The move kept on the live strategies (a new reading)
Trades: 47,486 engine trades of the 15 strategies on the coins `Book` reads (298 without a price bar). **29
strategy-coins have returns in `Book` but no trade diagnostics, so their trades are missing:** 026-03 on 11 coins,
018-05 and 026-04 on 6, 092-01 on 5, 032-01 on 1 (records made without the engine's diagnostics file; counted in
the result's `checks`). Best
close per trade against a random entry (same coin, side, bars held, window; 5 draws, seed 0); members = strategy-sides.
| Cell | Strategy-sides | Above random | p | With 30+ trades (as MOVE_KEPT) | Median excess, points | v21 (MOVE_KEPT) |
|---|---|---|---|---|---|---|
| down windows, before 2022 | 19 | **18** | 0.00008 | 17 of 18 | +1.14 | 16 of 21, +1.03 |
| down windows, from 2022 | 20 | **10** | 1.0 | 10 of 19 | +0.04 | 10 of 21, -0.04 |
| up windows, before 2022 | 19 | 14 | 0.064 | 12 of 16 | +0.71 | 12 of 19, +0.33 |
| up windows, from 2022 | 22 | 12 | 0.83 | 10 of 19 | +0.05 | 14 of 21, +0.34 |
**As expected and as on v21:** in down windows the strategies' entries found a larger move than a random entry before
2022 (18 of 19) and no longer from 2022 (10 of 20, half). The same reading as 2026-12-09: the weakening is at the
entry. The function counts every strategy-side with a trade (no minimum: not in the definition); MOVE_KEPT's 30-trade
minimum is given beside, read from the same rows.

## What is untested
- v21's expiry and move-kept numbers (P3, P4): not reproduced (a strategy alone is not a subject; v21 has no portfolio
  file).
- On real records, only through the hand-made tests: `parts` (choose / judge), the `difference` test, the
  `coin_regime` and `source_of_return` splits, the `old` coins filter, the `kept` and `mean` measures of trades,
  `calmar`, `worst_fall`, `return`.
- A portfolio file other than the live one.
- The `expected` reader covers comparisons of one cell's number with a value; an outcome comparing two cells ("lower
  in down than in up") must be written as two conditions on values.

## Addendum (2026-12-10, later the same night): the designer's additions to `common/comparison.md`
Built: split `coin_age` (old / new), split `bars_held` (trades: 1, 2, 3 to 5, 6 or more; refused for the other
subjects), filter `period` (all / before / from), measure `correlation`; a specification's `expected` is ignored (the
plan's). One rule changed: **`share_of_losses` (and the correlation's reference) is taken on the days split** (period,
year, window, market, market regime, fall), the other split values being parts of it. Before, a share was taken inside
each cell: the diagnosis's "portfolio, share of losses, fall × coin" would have given every coin 100 %.
- Tests: 50 passed (0.7 s), 7 new (one per addition, the share across coins, `expected` ignored, two refusals).
- P1-P4 rerun: their tables and checks are identical to the proof's (the `spec` echo lost `expected`).
- On the records, the diagnosis set's 12 specifications: all ran, 10.6 to 17.6 s. Fall × coin (d08): fall 1's 24 coin
  shares sum to 1.000, the top 6 (FIL, DOT, SHIB, GRT, AAVE, LTC) carry 49.2 % (WORST_FALLS: 50 %, counting held
  coin-days only). The coin regime (d06): 16,172 coin-days without a regime (counted in `checks`).
- Three specifications using the additions ran: correlation by market × period (11.4 s), kept by bars held × coin age
  against a random entry (18.2 s), mean by coin age from 2022 with the difference test (11.3 s). Not read against any
  earlier measure: untested beyond running and the hand-made tests.
