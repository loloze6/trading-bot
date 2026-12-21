---
plan: 133-01.c1_calm-broad-falls-continue_1d
idea: 133-01.c1_calm-broad-falls-continue
fit: exact
status: no effect
---
Situation check: 98 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (4268 of 4268; 90 % needed).
Evidence:
- Main measure: mean short-side 5-bar excess return of short cases: 0.00121698; t of the mean, cases summed per day: 0.183338 (threshold: confirm: mean > 0 with t >= 2 (and supporting check); reject: mean < 0 with t <= -2)
- Supporting check: mean excess above minus below median |forecast|: 0.000654833, passed: True
- Counts: independent case days: 191, cases: 813
- Decided by: The t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.183 (below 1), 191 cases (30 needed).
- Reading: The measure is the mean over cases and its t uses the workflow's day-clustered standard error (deviations summed per day); cases at exactly the median |forecast| are left out of the split, and the coin's mean 5-bar return is taken on the same non-overlapping grid of all its windows.
- Size: unusual move +0.06 % (t 0.12, the cases of one day together: 400 days) per case over 5 bars, 0.004 of the coin's usual move (11.90 %); normal drift in its direction -0.49 %, total -0.43 %; 1428 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.183 (below 1), 191 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-01.c1_calm-broad-falls-continue_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-01.c1_calm-broad-falls-continue_1d`
Measure: `measure.py`
