---
plan: 133-03.e2.e2.e1_twenty-day-volume-lean_1d
idea: 133-03.e2.e2.e1_twenty-day-volume-lean
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1474 of 1474; 90 % needed).
Evidence:
- Main measure: t of slope of 5-bar excess return on forecast (day-clustered): 0.93922; day-clustered t of OLS slope: 0.93922 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 100 independent cases)
- Supporting check: none
- Counts: independent grid cases with a positive forecast in rising calm: 284, days the cases fall on: 162
- Decided by: t = 0.94 lies between -2 and 2 on 284 cases: inconclusive rule. No effect (common/verdicts.md): t in the idea's direction +0.939 (below 1), 162 cases (30 needed).
- Reading: Independent cases = rising-calm grid bars (positions 0,5,10,... of each window) with forecast > 0 and a 5-bar forward return inside the window; excess = return minus the coin's mean grid 5-bar return over all its windows; 'cases of one day pooled' read as OLS slope of excess on forecast with standard errors clustered by UTC day (CR1 correction); the plan's 'fewer than 100 cases' is reported as not observable. Slope = 0.00140824 per forecast point.
- Size: unusual move +2.51 % (t 2.43, the cases of one day together: 229 days) per case over 5 bars, 0.201 of the coin's usual move (11.88 %); normal drift in its direction +0.93 %, total +3.44 %; 291 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.939 (below 1), 162 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03.e2.e2.e1_twenty-day-volume-lean_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e2.e2.e1_twenty-day-volume-lean_1d`
Measure: `measure.py`
