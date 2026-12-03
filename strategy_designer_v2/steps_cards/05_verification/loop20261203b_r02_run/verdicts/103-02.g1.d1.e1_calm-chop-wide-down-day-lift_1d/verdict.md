---
plan: 103-02.g1.d1.e1_calm-chop-wide-down-day-lift_1d
idea: 103-02.g1.d1.e1_calm-chop-wide-down-day-lift
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (664 of 664; 90 % needed).
Evidence:
- Main measure: mean unusual 5-bar move of the cases (return minus normal drift), before costs: -2.50227e-05; t of the mean, deviations summed per day: -0.00307941 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: slope of unusual move on signal-bar forecast: 0.0006997, passed: True
- Counts: cases: 405, distinct days: 250
- Decided by: The t is between -2 and 2, which is inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.003 (below 1), 405 cases (30 needed).
- Reading: Cases are taken from the recorded forecast as is (its regime veto already applied), the minimum is read as at least 30 cases and at least 30 distinct days, the day-clustered t uses a G/(G-1) correction, and the slope is the ordinary least-squares slope of the unusual move on the forecast.
- Size: unusual move -0.00 % (t -0.00, the cases of one day together: 250 days) per case over 5 bars, -0.005 of the coin's usual move (11.34 %); normal drift in its direction +0.51 %, total +0.51 %; 405 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.003 (below 1), 405 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.e1_calm-chop-wide-down-day-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-02.g1.d1.e1_calm-chop-wide-down-day-lift_1d`
Measure: `measure.py`
