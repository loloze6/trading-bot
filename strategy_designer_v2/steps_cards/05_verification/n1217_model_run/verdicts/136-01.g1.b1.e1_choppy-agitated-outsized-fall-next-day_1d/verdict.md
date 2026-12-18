---
plan: 136-01.g1.b1.e1_choppy-agitated-outsized-fall-next-day_1d
idea: 136-01.g1.b1.e1_choppy-agitated-outsized-fall-next-day
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (941 of 941; 90 % needed).
Evidence:
- Main measure: mean unusual next-day move of the cases (return minus coin's mean daily return): 0.0102512; t of the mean, cases of one day summed (read with the number of days): 1.95329 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 30 distinct days)
- Supporting check: least-squares slope of unusual move on forecast: -1.41367e-05, passed: False
- Counts: distinct days with cases: 190, cases: 262
- Decided by: The t lies between -2 and 2, which the plan reads as inconclusive.
- Reading: Situation = raw scaled_fall value > 0 (price fall when unrecorded), side long, regime left out of the check; cases are forecast bets of >= 2 points from the lowest long level since the last bet on choppy-agitated bars with a next bar in the window; t uses a day-clustered standard error (case deviations summed per day) with G/(G-1) correction; fewer than 30 days is reported as not observable.
- Size: unusual move +1.03 % (t 1.96, the cases of one day together: 190 days) per case over 1 bars, 0.201 of the coin's usual move (5.25 %); normal drift in its direction +0.15 %, total +1.18 %; 262 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.953 (not below 1), 190 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/136-01.g1.b1.e1_choppy-agitated-outsized-fall-next-day_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.g1.b1.e1_choppy-agitated-outsized-fall-next-day_1d`
Measure: `measure.py`
