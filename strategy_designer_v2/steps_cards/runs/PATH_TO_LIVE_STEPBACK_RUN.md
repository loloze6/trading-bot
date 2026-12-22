# Step back on the five tests: does each one's process support its decision? (2026-12-22)

**Asked by the operator:** "make a step back review of the current test process, especially on test process VS decision it makess, to see what are the weak
points (bias, unbalanced period or coin, risk of overfitting) and how to fix / mitigate them." Measures only; nothing changed in the card or the code. No
expected outcome was written before. Card: `../common/path_to_live.md`. Scripts: `path_to_live_stepback/`.

## Test 1, strategy candidate (`test1_candidates.py`, `test1_stricter.py`; the 290 candidates, research coins, after costs, t of the daily return)
| Measure | 290 candidates (median) | v27's 37 |
|---|---|---|
| Share of the total gain made before 2022 | **83 %** | 74 % |
| Share of the bets (coin-days in position) before 2022 | 32 % | 32 % |
| t before 2022 / from 2022 / from 2025 | 3.2 / **1.0** / -0.1 | 2.8 / 1.2 / 0.1 |
| t of 2 or more from 2022 alone | 13 % of them | 14 % |
| losing from 2025 | 54 % of them | 38 % |
| t falls under 2 without its two main coins | 37 % of them | 38 % |
- **Coins a day (median):** 3 in 2016, 5 in 2017, 7 in 2018, 17 in 2021, 25 in 2025: a day of 2016 with 3 coins weighs as much as a day of 2025 with 25.
- **Luck:** about 2,040 ideas tried (count of 2026-12-14); at t of 2, about 45 useless ones pass by chance; at t of 3, about 3.
- **Would a stricter check choose better?** Read to 2023, judged from 2024 (all 290 were chosen knowing 2024 to 2026, so the levels flatter; the order is what counts):
  | Kept | Strategies | Median Sharpe from 2024 | Gaining from 2024 |
  |---|---|---|---|
  | all | 290 | 0.56 | 76 % |
  | t of 2 or more | 247 | 0.65 | 79 % |
  | **t of 3 or more** | 157 | **0.80** | **89 %** |
  | t of 1 or more in 2022-23 | 70 | 0.69 | 87 % |
  | losing in 2022-23 | 40 | 0.53 | 75 % |
  A higher bar on all the years sorts better than a check on the recent years alone (rank correlation with what follows: 0.55 against 0.30). To be tried as a rule in the
  replay without hindsight before any adoption: on 2026-12-04 choosing strategies by their result was worse out of sample (topic 74).

## Test 2, portfolio candidate
All 25 versions from v3 to v27 were "ready": it never said no. Every version is made of strategies that pay on these years. The same
versions without hindsight: v8 (rebuilt records: v9) +80 % to +26 %; v27 +91 % to +68 %, +54 % without the run that read every year.

## Test 3, choice (`test3_rules.py`; v8 and v27 as traded live, drawn again in blocks of 20 days)
| Rule | Two equal versions: answers BETTER | A gap half of v27's: BETTER | A gap like v27's: BETTER |
|---|---|---|---|
| the card: higher on all years and from 2022 | **33 %** | 71 % | 90 % |
| **and the gap at least 1 error** | **14 %** | 60 % | 89 % |
| and 60 % of the 4-month windows won | 8 % | 43 % | 83 % |
| and the gap at least 1.65 errors | 5 % | 43 % | 86 % |
v27 against v8: gap of 3.2 errors on all years, 1.5 from 2022; 24 of 32 windows won (v27's records still lack 200 strategy-coin pairs).

## Test 4, final test
The 110 days by month: the coins +37.6 % in September, then -14.4, -24.3, -7.9 %. v8 +7.5 % in September, -0.9 % in the three months after; v27 +1.2 %, then -0.5 %. **One month made the whole
result.** Its power is the review's: a version whose edge is gone is caught 36 % of the time at 110 days, 73 to 80 % at 365.

## Test 5, go-live
It proves that the bot does what the backtest says, not that the backtest's assumptions hold: the costs are assumed (the fee is confirmed, 0.05 %; the spread and slippage are not yet compared with
the live fills), and the positions a restart loses are invisible to it (134 of 195 USD on 2026-12-21).

## All the tests
- The same years serve to find, build and choose. The building rule itself was chosen among about 90 variants on them.
- The unused days were already read once, for v8, v24 and v27.
- **Prices:** the research reads spot (Kraken's mostly), the bot trades futures. Kraken Futures prices start on 2022-03-23: alone, with 962 days of warm-up, they leave nothing to test before
  2024-11. The two differ by 0.002 to 0.05 % (topic 9).

## What came of it (2026-12-22, with the operator)
- **Test 1: unchanged.** A minimum certainty of the profit, tried in the replay without hindsight (222 strategies, the building rule in force, 2018 to 2026, at a 20 % fall): none
  +54.5 % a year with 29 strategies held; t of 2, +21.6 % (21 held); t of 3, +42.5 % (11 held). Strategies chosen that way last better one by one, the portfolio loses the variety.
- **The idea verdict does not sort what will go on paying** (163 strategies recomputed exactly on the years to 2023): rank correlation of its t with the Sharpe from 2024, 0.02; of the profit's t, 0.61.
- **Test 3:** the lead must be larger than what luck explains, computed at each comparison. **Test 4:** once, final, on 12 months kept aside. Tests 2 and 5: unchanged. One price series, spot then Futures.
