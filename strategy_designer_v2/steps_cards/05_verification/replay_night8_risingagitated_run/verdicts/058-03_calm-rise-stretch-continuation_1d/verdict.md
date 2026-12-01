---
plan: 058-03_calm-rise-stretch-continuation_1d
idea: 058-03_calm-rise-stretch-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1277 of 1277; 90 % needed).
Evidence:
- Main measure: t of the slope of the drift-adjusted 5-bar return on the forecast (grid bars, forecast > 0, same-day cases pooled): 2.07562; slope t, day-clustered (slope = 0.0028085538104582032): 2.07562 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive; minimum 100 grid cases and 60 distinct days)
- Supporting check: none
- Counts: grid cases with forecast > 0: 250, distinct days: 137
- Decided by: Confirm rule met: the slope is positive with t >= 2.
- Reading: Same-day cases are pooled by a day-clustered (cluster-robust) standard error of the OLS slope with the usual small-sample factor; the drift is the coin's mean 5-bar return on the non-overlapping grid of all its windows; the plan's minimum counts (100 cases, 60 days) are applied as 'not observable' when unmet.
- Size: unusual move -0.64 % (t -0.74, the cases of one day together: 206 days) per case over 5 bars, -0.063 of the coin's usual move (10.60 %); normal drift in its direction +0.64 %, total -0.00 %; 268 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.7746 on the check folds against +2.076 on every fold
Plan: `steps_cards/03_test_plan/replay_night8_risingagitated_run/plans/058-03_calm-rise-stretch-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/backtests/058-03_calm-rise-stretch-continuation_1d`
Measure: `measure.py`
