---
plan: 104-04.b1_wide-three-day-rise-more-coins_1d
idea: 104-04.b1_wide-three-day-rise-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1657 of 1657; 90 % needed).
Evidence:
- Main measure: Welch t of excess 5-bar forward return, top half minus bottom half of positive forecast: -0.00446274; Welch t: -0.29331 (threshold: confirm if t >= 2 and top-half mean excess > 0; reject if t <= -2; else inconclusive; at least 40 cases per half)
- Supporting check: mean excess 5-bar return of top-half cases above 0: -0.000354723, passed: False
- Counts: cases: 344, top-half cases: 172, bottom-half cases: 172
- Decided by: Welch t between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.293 (below 1), 172 cases (30 needed).
- Reading: Situation checked as the 3-bar close return above 0 inside each window (first 3 rows of a window left out); cases are pooled over all coins and split into halves by rank of the forecast (ties broken by coin, window and bar order, the middle case dropped when the count is odd); each coin's mean 5-bar return is taken on the same non-overlapping grid over all its windows.
- Size: unusual move -0.35 % (t -0.44, the cases of one day together: 357 days) per case over 5 bars, -0.035 of the coin's usual move (11.55 %); normal drift in its direction +0.80 %, total +0.46 %; 500 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.293 (below 1), 172 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r06_run/plans/104-04.b1_wide-three-day-rise-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/104-04.b1_wide-three-day-rise-more-coins_1d`
Measure: `measure.py`
