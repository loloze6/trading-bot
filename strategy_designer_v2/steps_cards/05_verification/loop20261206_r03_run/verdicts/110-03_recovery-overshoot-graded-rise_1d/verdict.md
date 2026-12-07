---
plan: 110-03_recovery-overshoot-graded-rise_1d
idea: 110-03_recovery-overshoot-graded-rise
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (5 of 5; 90 % needed).
Evidence:
- Main measure: mean excess 5-day return of long cases over the coin's drift: -0.0815699; t of the mean, cases of one day pooled: -4.67841 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess return on signal-bar forecast: 0.00681941, passed: True
- Counts: distinct days with cases: 2, cases: 3
- Decided by: Only 2 distinct days with cases, under the 30 the plan requires for a verdict.
- Reading: situation recomputed from closes inside each window (largest one-day fall of the last 5 bars over the ddof-1 std of the last 20 one-day returns >= 2, and close above the max of the 5 prior closes, the latter read from the recorded above_prefall raw value when present); active bars too close to a window's start to recompute the fall (3) are left out of the agreement; a case is the first long bet (forecast rise >= 2 from its lowest positive level since the last bet, from 0 after a flat) in each 5-bar grid cell counted from each window's first row, its 5-bar return must end inside the window, the drift is the coin's mean 5-bar return on that grid over all its windows, the t uses per-day summed deviations with a D/(D-1) correction, and the slope is an OLS of excess on the signal bar's forecast.
- Size: unusual move -8.16 % (t -6.62, the cases of one day together: 2 days) per case over 5 bars, -0.801 of the coin's usual move (11.90 %); normal drift in its direction +0.68 %, total -7.48 %; 3 cases
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/110-03_recovery-overshoot-graded-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/110-03_recovery-overshoot-graded-rise_1d`
Measure: `measure.py`
