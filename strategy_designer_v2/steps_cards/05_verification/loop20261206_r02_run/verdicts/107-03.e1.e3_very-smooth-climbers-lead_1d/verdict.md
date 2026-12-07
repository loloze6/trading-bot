---
plan: 107-03.e1.e3_very-smooth-climbers-lead_1d
idea: 107-03.e1.e3_very-smooth-climbers-lead
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1914 of 1914; 90 % needed).
Evidence:
- Main measure: pooled slope of excess 5-day return (vs holding) on forecast, rising calm grid cases with forecast > 0: 0.0016983; t of slope, clustered by day: 1.75861 (threshold: confirm: t >= 2 with top-fifth check passing; reject: t <= -2)
- Supporting check: top-fifth forecast mean excess minus other positive-forecast cases: 0.0258925, passed: True
- Counts: grid cases with forecast above 0: 375, distinct days: 207
- Decided by: The slope's t is between -2 and 2 (inconclusive).
- Reading: Slope is OLS of excess on forecast with intercept, its t from standard errors clustered by day (each day's score contributions summed into one); the top fifth is the cases with forecast at or above the 80th percentile of the cases' forecasts; holding is the coin's mean 5-day return over its whole non-overlapping grid in all windows.
- Size: unusual move +0.00 % (t 0.00, the cases of one day together: 217 days) per case over 5 bars, -0.006 of the coin's usual move (11.92 %); normal drift in its direction +0.87 %, total +0.87 %; 286 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.759 (not below 1), 375 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-03.e1.e3_very-smooth-climbers-lead_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-03.e1.e3_very-smooth-climbers-lead_1d`
Measure: `measure.py`
