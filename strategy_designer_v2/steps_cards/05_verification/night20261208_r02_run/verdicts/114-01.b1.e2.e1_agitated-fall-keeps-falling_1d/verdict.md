---
plan: 114-01.b1.e2.e1_agitated-fall-keeps-falling_1d
idea: 114-01.b1.e2.e1_agitated-fall-keeps-falling
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (4854 of 4854; 90 % needed).
Evidence:
- Main measure: mean short-signed 28-bar excess return over holding, agitated grid bars with forecast < 0: -0.0181048; t of the mean, cases of one day summed: -0.542215 (threshold: confirm: mean > 0 with t >= 2 (and supporting difference > 0); reject: mean < 0 with t <= -2)
- Supporting check: deeper-fall half minus shallower half, mean short-signed excess return (Welch t -0.590): -0.0247289, passed: False
- Counts: independent days carrying cases: 53, cases: 158
- Decided by: The main measure's t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.542 (below 1), 53 cases (30 needed).
- Reading: The grid starts at each window's first row with the 28-bar return inside the window; holding is each coin's mean grid 28-bar return over all its windows; the t uses the mean over cases with a standard error from deviations summed per UTC day; the deeper half is forecast <= the median forecast, the shallower half forecast > it; and the plan's 'fewer than 30 independent days' rule is applied as a minimum count, giving 'not observable'.
- Size: unusual move -0.05 % (t -0.02, the cases of one day together: 186 days) per case over 28 bars, 0.002 of the coin's usual move (29.09 %); normal drift in its direction -3.65 %, total -3.70 %; 277 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.542 (below 1), 53 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-01.b1.e2.e1_agitated-fall-keeps-falling_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01.b1.e2.e1_agitated-fall-keeps-falling_1d`
Measure: `measure.py`
