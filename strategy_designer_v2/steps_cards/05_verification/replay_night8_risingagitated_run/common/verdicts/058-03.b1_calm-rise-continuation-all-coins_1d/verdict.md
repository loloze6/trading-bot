---
plan: 058-03.b1_calm-rise-continuation-all-coins_1d
idea: 058-03.b1_calm-rise-continuation-all-coins
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2201 of 2201; 90 % needed).
Evidence:
- Main measure: slope of the 5-bar excess forward return on the forecast (forecast > 0, non-overlapping grid): 0.00219179; slope t (day-clustered): 2.31792 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; minimum 100 grid cases on at least 30 distinct days)
- Supporting check: none
- Counts: grid cases with forecast above 0: 435, distinct days: 206
- Decided by: The slope is positive with t >= 2 (confirm rule).
- Reading: Situation = raw ma_dist (close above its 20-day SMA) > 0 with a positive forecast, recomputed from closes where the raw value is not recorded; the coin's mean 5-bar return is the mean of all its non-overlapping grid returns over all its windows; the slope's t uses a day-clustered standard error (cases summed per UTC day, G/(G-1) correction); the plan's minimum counts, when not reached, give 'not observable'.
- Size: unusual move -0.94 % (t -1.20, the cases of one day together: 305 days) per case over 5 bars, -0.089 of the coin's usual move (11.28 %); normal drift in its direction +0.75 %, total -0.19 %; 459 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/replay_night8_risingagitated_run/plans/058-03.b1_calm-rise-continuation-all-coins_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/common/backtests/058-03.b1_calm-rise-continuation-all-coins_1d`
Measure: `measure.py`
