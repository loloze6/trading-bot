---
plan: 133-02.e2.e1_volume-lean-ten-day-drift_1d
idea: 133-02.e2.e1_volume-lean-ten-day-drift
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2647 of 2647; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess return (vs coin's mean 10-bar return) on forecast, in-regime grid bars: 0.00266306; OLS slope t: 2.33 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive)
- Supporting check: none
- Counts: in-regime grid cases: 482, in-regime grid cases with forecast above 0: 265
- Decided by: The slope is positive with t >= 2.
- Reading: Grid = rows 0,10,20,... of each window with the close 10 rows later in the same window; holding = the coin's mean 10-bar return over that grid in all its windows (all regimes); OLS slope with intercept and classical t; the plan's 'fewer cases -> inconclusive' is reported as 'not observable' per the workflow.
- Size: unusual move +2.95 % (t 2.46, the cases of one day together: 271 days) per case over 10 bars, 0.176 of the coin's usual move (16.68 %); normal drift in its direction +1.48 %, total +4.43 %; 359 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-02.e2.e1_volume-lean-ten-day-drift_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/common/backtests/133-02.e2.e1_volume-lean-ten-day-drift_1d`
Measure: `measure.py`
