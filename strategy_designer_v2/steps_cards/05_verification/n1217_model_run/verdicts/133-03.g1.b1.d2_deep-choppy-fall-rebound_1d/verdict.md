---
plan: 133-03.g1.b1.d2_deep-choppy-fall-rebound_1d
idea: 133-03.g1.b1.d2_deep-choppy-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (3408 of 3408; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return of bars with forecast > 0: 0.00310638; t (cases of one day summed as one): 1.66729 (threshold: confirm: > 0 with t >= 2 and supporting check passes; reject: < 0 with t <= -2)
- Supporting check: mean excess return, top third of forecast minus bottom third: 0.00505697, passed: True
- Counts: cases: 3377, distinct days: 1681
- Decided by: The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive.
- Reading: Cases are bars with forecast > 0 and a next close in the same window; excess = next-day return minus the coin's mean daily return over all its windows; the t is the weighted mean over a day-clustered standard error (weighted deviations summed per UTC day, with G/(G-1) correction); the top and bottom thirds are the first and last floor(n/3) cases ranked by forecast (ties broken by coin, time), compared on unweighted mean excess.
- Size: unusual move +0.06 % (t 0.33, the cases of one day together: 1148 days) per case over 1 bars, 0.019 of the coin's usual move (5.34 %); normal drift in its direction +0.16 %, total +0.22 %; 2067 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.667 (not below 1), 3377 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/133-03.g1.b1.d2_deep-choppy-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-03.g1.b1.d2_deep-choppy-fall-rebound_1d`
Measure: `measure.py`
