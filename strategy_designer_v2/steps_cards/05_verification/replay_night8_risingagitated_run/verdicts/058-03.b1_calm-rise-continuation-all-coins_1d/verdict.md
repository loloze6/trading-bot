---
plan: 058-03.b1_calm-rise-continuation-all-coins_1d
idea: 058-03.b1_calm-rise-continuation-all-coins
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2228 of 2228; 90 % needed).
Evidence:
- Main measure: slope of the 5-bar excess forward return on the forecast (forecast > 0, non-overlapping grid): 0.00298791; slope t (day-clustered): 2.96633 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; minimum 100 grid cases on at least 30 distinct days)
- Supporting check: none
- Counts: grid cases with forecast above 0: 438, distinct days: 180
- Decided by: The slope is positive with t >= 2 (confirm rule).
- Reading: Situation = raw ma_dist (close above its 20-day SMA) > 0 with a positive forecast, recomputed from closes where the raw value is not recorded; the coin's mean 5-bar return is the mean of all its non-overlapping grid returns over all its windows; the slope's t uses a day-clustered standard error (cases summed per UTC day, G/(G-1) correction); the plan's minimum counts, when not reached, give 'not observable'.
- Size: unusual move -0.72 % (t -0.91, the cases of one day together: 292 days) per case over 5 bars, -0.065 of the coin's usual move (11.38 %); normal drift in its direction +0.76 %, total +0.04 %; 451 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.002905 on the check folds against +0.002988 on every fold
Plan: `steps_cards/03_test_plan/replay_night8_risingagitated_run/plans/058-03.b1_calm-rise-continuation-all-coins_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/backtests/058-03.b1_calm-rise-continuation-all-coins_1d`
Measure: `measure.py`
