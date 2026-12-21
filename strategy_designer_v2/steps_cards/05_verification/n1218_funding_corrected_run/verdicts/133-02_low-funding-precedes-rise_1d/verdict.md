---
plan: 133-02_low-funding-precedes-rise_1d
idea: 133-02_low-funding-precedes-rise
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of 5-day excess return on post_pipeline_value: -1.07715e-05; slope t, day-clustered: -0.0232165 (threshold: confirm if t >= 2 with supporting check passing; reject if t <= -2)
- Supporting check: forecast-weighted mean 5-day excess return on cases with forecast > 0: -9.12536e-05, passed: False
- Counts: cases: 4485, cases with a forecast above 0: 2194, distinct days among cases with a forecast above 0: 371
- Decided by: The slope's t lies between -2 and 2, neither a confirm nor a reject. No effect (common/verdicts.md): t in the idea's direction -0.023 (below 1), 371 cases (30 needed).
- Reading: Excess return uses the coin's mean 5-day return over the same non-overlapping grid of all its windows; 'cases of one day summed together' is read as a day-clustered (sandwich, G/(G-1)) standard error of the slope; 'forecast' for the supporting check and the minimum counts is post_pipeline_value; the plan's minimum counts map to 'not observable' as the workflow requires.
- Size: unusual move -0.30 % (t -0.90, the cases of one day together: 1092 days) per case over 5 bars, -0.026 of the coin's usual move (11.73 %); normal drift in its direction +0.47 %, total +0.17 %; 2576 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.023 (below 1), 371 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-02_low-funding-precedes-rise_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-02_low-funding-precedes-rise_1d`
Measure: `measure.py`
