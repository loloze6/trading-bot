---
plan: 099-01.b1.b1_high-close-fade-all-coins_1d
idea: 099-01.b1.b1_high-close-fade-all-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3955 of 3955; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 2-bar return on close_loc post_pipeline_value: 0.000325263; slope t, SEs clustered by day: 0.92417 (threshold: slope > 0 with t >= 2 confirms (with top-minus-bottom < 0); t <= -2 rejects; else inconclusive)
- Supporting check: mean excess 2-bar return, top third minus bottom third of raw close location: -0.00489214, passed: True
- Counts: independent 2-bar cases in the regime: 1957, days of the cases: 806
- Decided by: The slope t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.924 (below 1), 806 cases (30 needed).
- Reading: Cases are rising-calm bars on each window's 0,2,4,... grid with a 2-bar return inside the window; the forecast is the recorded close_loc post_pipeline_value, recomputed from prices only where not recorded; the mean is the coin's mean 2-bar return on the same grid over all its windows; day-clustered SEs use the CR1 small-sample factor; thirds are equal-count rank terciles of the raw close location; the plan's minimum of 100 cases is applied as 'not observable' per the workflow.
- Size: unusual move +0.33 % (t 1.38, the cases of one day together: 784 days) per case over 2 bars, 0.052 of the coin's usual move (7.25 %); normal drift in its direction -0.34 %, total -0.01 %; 1453 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.924 (below 1), 806 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/099-01.b1.b1_high-close-fade-all-coins_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/099-01.b1.b1_high-close-fade-all-coins_1d`
Measure: `measure.py`
