---
plan: 058-03_calm-rise-stretch-continuation_1d
idea: 058-03_calm-rise-stretch-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2201 of 2201; 90 % needed).
Evidence:
- Main measure: t of the slope of the drift-adjusted 5-bar return on the forecast (grid bars, forecast > 0, same-day cases pooled): 2.31525; slope t, day-clustered (slope = 0.002191785006165934): 2.31525 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive; minimum 100 grid cases and 60 distinct days)
- Supporting check: none
- Counts: grid cases with forecast > 0: 435, distinct days: 206
- Decided by: Confirm rule met: the slope is positive with t >= 2.
- Reading: Same-day cases are pooled by a day-clustered (cluster-robust) standard error of the OLS slope with the usual small-sample factor; the drift is the coin's mean 5-bar return on the non-overlapping grid of all its windows; the plan's minimum counts (100 cases, 60 days) are applied as 'not observable' when unmet.
- Size: unusual move -0.94 % (t -1.20, the cases of one day together: 305 days) per case over 5 bars, -0.089 of the coin's usual move (11.28 %); normal drift in its direction +0.75 %, total -0.19 %; 459 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/replay_night8_risingagitated_run/plans/058-03_calm-rise-stretch-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/common/backtests/058-03_calm-rise-stretch-continuation_1d`
Measure: `measure.py`
