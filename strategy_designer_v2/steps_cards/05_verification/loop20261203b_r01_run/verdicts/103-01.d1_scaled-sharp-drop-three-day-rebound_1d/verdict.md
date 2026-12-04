---
plan: 103-01.d1_scaled-sharp-drop-three-day-rebound_1d
idea: 103-01.d1_scaled-sharp-drop-three-day-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1073 of 1073; 90 % needed).
Evidence:
- Main measure: t of the OLS slope of excess 3-day return on forecast, pooled, regime grid bars: 1.32482; OLS slope t: 1.32482 (threshold: t >= 2 confirms (with the check), t <= -2 rejects, otherwise inconclusive)
- Supporting check: mean excess 3-day return, top quarter minus other three quarters (forecast > 0): 0.016535, passed: True
- Counts: grid bars in the regime: 707, grid bars in the regime with forecast above 0: 321, top quarter: 80
- Decided by: The slope's t is between -2 and 2, which the plan calls inconclusive.
- Reading: The coin's mean 3-day return is taken over the full non-overlapping grid of all its windows; the regression is on every in-regime grid bar, zero forecasts included; the top quarter is the floor(n/4) highest-forecast bars among the in-regime grid bars with forecast above 0; and the plan's 'fewer cases' rule is reported as not observable.
- Size: unusual move +0.48 % (t 0.96, the cases of one day together: 367 days) per case over 3 bars, 0.066 of the coin's usual move (8.52 %); normal drift in its direction +0.53 %, total +1.01 %; 507 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.325 (not below 1), 80 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/103-01.d1_scaled-sharp-drop-three-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/103-01.d1_scaled-sharp-drop-three-day-rebound_1d`
Measure: `measure.py`
