---
plan: 114-06.c1.b1_steady-deep-fall-more-coins_1d
idea: 114-06.c1.b1_steady-deep-fall-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of (28-bar return minus coin's mean 28-bar return) x -forecast/10 on grid bars with forecast <= -2: -0.0195893; t of the mean, cases of one day summed: -0.766664 (threshold: confirm: positive with t >= 2 (and check passes); reject: negative with t <= -2)
- Supporting check: mean excess 28-bar return, more-spread half minus less-spread half (split at median fall_smoothness post_pipeline_value): 0.00829199, passed: False
- Counts: independent case-days: 102, cases: 562
- Decided by: The main t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.767 (below 1), 102 cases (30 needed).
- Reading: The main t uses the mean over cases with deviations summed per UTC day (day-clustered standard error), the coin's mean 28-bar return is the mean over its non-overlapping grid returns in all windows, and the more-spread half is the cases with fall_smoothness post_pipeline_value strictly below the median (more negative), with an unweighted excess-return difference tested by Welch t over cases.
- Size: unusual move +1.60 % (t 0.99, the cases of one day together: 453 days) per case over 28 bars, 0.024 of the coin's usual move (29.90 %); normal drift in its direction -5.16 %, total -3.56 %; 841 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.767 (below 1), 102 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-06.c1.b1_steady-deep-fall-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-06.c1.b1_steady-deep-fall-more-coins_1d`
Measure: `measure.py`
