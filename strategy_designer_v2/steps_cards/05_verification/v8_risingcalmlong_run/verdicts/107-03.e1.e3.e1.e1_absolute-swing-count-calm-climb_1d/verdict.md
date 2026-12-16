---
plan: 107-03.e1.e3.e1.e1_absolute-swing-count-calm-climb_1d
idea: 107-03.e1.e3.e1.e1_absolute-swing-count-calm-climb
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1982 of 1982; 90 % needed).
Evidence:
- Main measure: OLS slope of excess forward 5-bar return on raw swings-spanned value, controlling raw 20-day return: 0.00905628; t of slope, SE clustered by day: 0.704534 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 150 independent grid cases)
- Supporting check: none
- Counts: independent grid cases: 508, days (clusters): 228
- Decided by: Inconclusive: the slope's t = 0.70 lies between -2 and 2 (or cannot be computed) on 508 grid cases. No effect (common/verdicts.md): t in the idea's direction +0.705 (below 1), 508 cases (30 needed).
- Reading: Cases are bars on each window's 0,5,10,... grid where the raw value is recorded, with a full 5-bar future and 20 prior bars in the same window; the coin's mean is taken over its whole grid in all windows; the OLS has an intercept, and its SEs are clustered by UTC date with the CR1 correction.
- Size: unusual move +0.77 % (t 0.96, the cases of one day together: 249 days) per case over 5 bars, 0.056 of the coin's usual move (11.88 %); normal drift in its direction +0.94 %, total +1.70 %; 353 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.705 (below 1), 508 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/107-03.e1.e3.e1.e1_absolute-swing-count-calm-climb_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-03.e1.e3.e1.e1_absolute-swing-count-calm-climb_1d`
Measure: `measure.py`
