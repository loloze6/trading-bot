---
plan: 040-02.g1_falling-agitated-fall-rebound_1d
idea: 040-02.g1_falling-agitated-fall-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1396 of 1396; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on the forecast (in-regime down days): 2.43906e-05; slope t, SE clustered by day: 0.0911414 (threshold: t >= 2 confirms (with weighted mean excess > 0); t <= -2 rejects)
- Supporting check: forecast-weighted mean next-day excess return > 0: 0.00279114, passed: True
- Counts: in-regime down days: 1379, distinct dates: 627
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.091 (below 1), 627 cases (30 needed).
- Reading: Situation = bars with the raw day_fall above 0 (recomputed from closes where not recorded) on the long side, regime left out of the check; cases = in-regime (falling, agitated) bars with forecast > 0 and a next close in the same window, x = day_fall post_pipeline_value (forecast where missing), OLS with intercept and a day-clustered sandwich SE without small-sample correction, and the plan's 'fewer than the minimum' rule mapped to 'not observable'.
- Size: unusual move +0.25 % (t 0.88, the cases of one day together: 462 days) per case over 1 bars, 0.045 of the coin's usual move (5.08 %); normal drift in its direction +0.08 %, total +0.32 %; 940 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.091 (below 1), 627 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/040-02.g1_falling-agitated-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/040-02.g1_falling-agitated-fall-rebound_1d`
Measure: `measure.py`
