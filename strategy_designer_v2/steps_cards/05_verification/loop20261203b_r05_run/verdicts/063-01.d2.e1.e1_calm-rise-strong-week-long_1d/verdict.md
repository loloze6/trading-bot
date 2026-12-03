---
plan: 063-01.d2.e1.e1_calm-rise-strong-week-long_1d
idea: 063-01.d2.e1.e1_calm-rise-strong-week-long
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1649 of 1649; 90 % needed).
Evidence:
- Main measure: clustered-by-day t of the slope of drift-adjusted next-10-day return on the forecast: 0.704416; OLS slope t, standard errors clustered by day: 0.704416 (threshold: confirm if t >= 2 (with mean > 0 and >= 30 cases); reject if t <= -2)
- Supporting check: mean drift-adjusted 10-day return of positive-forecast cases above 0: 0.0056866, passed: True
- Counts: positive-forecast grid cases: 156, days: 88
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.704 (below 1), 156 cases (30 needed).
- Reading: Grid bars at positions 0,10,20,... of each window with a full 10-bar forward return; the coin's mean 10-day return is the mean over that grid in all its windows; 'cases of the same day taken together' is read as an OLS slope (with intercept) whose standard error is clustered by UTC day (CR1 correction); the plan's 'fewer than 30 cases' is applied as the minimum count, giving 'not observable'.
- Size: unusual move +0.25 % (t 0.23, the cases of one day together: 201 days) per case over 10 bars, -0.023 of the coin's usual move (14.09 %); normal drift in its direction +1.63 %, total +1.88 %; 276 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.704 (below 1), 156 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1_calm-rise-strong-week-long_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1_calm-rise-strong-week-long_1d`
Measure: `measure.py`
