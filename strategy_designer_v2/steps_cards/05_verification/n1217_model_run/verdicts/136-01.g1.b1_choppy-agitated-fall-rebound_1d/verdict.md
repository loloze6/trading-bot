---
plan: 136-01.g1.b1_choppy-agitated-fall-rebound_1d
idea: 136-01.g1.b1_choppy-agitated-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (943 of 943; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean unusual 2-bar move after the cases: 0.00782884; t of the weighted mean, cases of one day summed: 1.44242 (threshold: confirm: > 0 with t >= 2 and Spearman > 0; reject: < 0 with t <= -2)
- Supporting check: Spearman(forecast, unusual 2-bar move) > 0: 0.0797637, passed: True
- Counts: cases: 473, distinct days: 316
- Decided by: The t lies between -2 and 2 (or is undefined), which the plan calls inconclusive.
- Reading: Cases are bars at positions 0, 2, 4, ... of each window with forecast > 0, regime_trend 'choppy' and regime_agitation 'agitated' and a close 2 bars later in the same window; the normal drift is the coin's mean 2-bar return on that grid over all its windows; t is the weighted mean over a day-clustered standard error (weighted deviations summed per day, small-sample factor D/(D-1)); the minimum is read as at least 50 cases and at least 30 distinct days, either one missing making the result not observable; the situation is a raw scaled_fall value > 0 (price fall when the raw value is not recorded), on the long side.
- Size: unusual move +0.81 % (t 1.99, the cases of one day together: 410 days) per case over 2 bars, 0.111 of the coin's usual move (7.36 %); normal drift in its direction +0.30 %, total +1.11 %; 584 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.442 (not below 1), 473 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/136-01.g1.b1_choppy-agitated-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.g1.b1_choppy-agitated-fall-rebound_1d`
Measure: `measure.py`
