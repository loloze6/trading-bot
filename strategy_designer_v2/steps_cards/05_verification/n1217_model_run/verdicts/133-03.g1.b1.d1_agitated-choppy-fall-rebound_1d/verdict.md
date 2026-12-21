---
plan: 133-03.g1.b1.d1_agitated-choppy-fall-rebound_1d
idea: 133-03.g1.b1.d1_agitated-choppy-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (943 of 943; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (choppy agitated, forecast > 0): 0.000354859; OLS slope t, clustered by day: 1.2591 (threshold: confirm: slope t >= 2 with mean excess > 0; reject: slope t <= -2; at least 100 cases on 60 distinct days)
- Supporting check: mean next-day excess return > 0: 0.00318065, passed: True
- Counts: down-day cases in the regime: 936, distinct days: 625
- Decided by: A slope t between -2 and 2 is inconclusive.
- Reading: Situation = raw scaled_fall above 0 (the close below the previous close where the raw value is not recorded), expected side long; cases are choppy-agitated bars with forecast > 0 and a next close in the same window, every bar counted (1-bar horizon); slope by OLS with intercept of excess return on the forecast, its t from standard errors clustered by UTC calendar day (CR1 correction); 'down-day cases' = these cases.
- Size: unusual move +0.25 % (t 0.86, the cases of one day together: 441 days) per case over 1 bars, 0.054 of the coin's usual move (5.25 %); normal drift in its direction +0.15 %, total +0.40 %; 646 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.259 (not below 1), 936 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/133-03.g1.b1.d1_agitated-choppy-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-03.g1.b1.d1_agitated-choppy-fall-rebound_1d`
Measure: `measure.py`
