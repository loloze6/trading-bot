---
plan: 096-02.c2.g2_calm-uptrend-wide-day-decline_1d
idea: 096-02.c2.g2_calm-uptrend-wide-day-decline
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3974 of 3974; 90 % needed).
Evidence:
- Main measure: slope of 15-day forward excess return (minus coin's normal 15-day drift) on |forecast|: -0.00153511; OLS slope t, clustered by day: -0.697497 (threshold: confirm: slope < 0 with day-clustered t <= -2 and supporting check passes; reject: slope > 0 with t >= +2)
- Supporting check: position-weighted mean 15-day short-side excess return: -0.00977962, passed: False
- Counts: independent grid cases: 257, days with cases: 107
- Decided by: The slope's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction +0.697 (below 1), 107 cases (30 needed).
- Reading: Situation check counts an active bar as agreeing when the width component's raw value (recorded, else rebuilt from prices) is positive and the forecast is negative; the drift is the coin's mean 15-bar return on the non-overlapping grid of all its windows; the slope is OLS with intercept and its t uses standard errors clustered by calendar day (cases of one day pooled, G/(G-1) correction); 'position-weighted' uses |postRebalance_current_allocation| on the grid bar as the weight; the plan's 'fewer than 30 independent grid cases' is applied as the minimum count.
- Size: unusual move +0.41 % (t 0.30, the cases of one day together: 202 days) per case over 15 bars, 0.030 of the coin's usual move (22.23 %); normal drift in its direction -2.71 %, total -2.30 %; 310 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.697 (below 1), 107 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/096-02.c2.g2_calm-uptrend-wide-day-decline_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/096-02.c2.g2_calm-uptrend-wide-day-decline_1d`
Measure: `measure.py`
