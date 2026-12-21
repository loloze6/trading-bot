---
plan: 133-04_lone-fall-continues_1d
idea: 133-04_lone-fall-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean drift-adjusted 5-bar short return on grid bars with forecast < 0: 0.0069674; t of the mean, cases of one day summed (day-clustered): 0.958411 (threshold: mean > 0 with t >= 2 (and slope > 0) to confirm; mean < 0 with t <= -2 to reject)
- Supporting check: OLS slope of drift-adjusted short return on |forecast|: -0.000984476, passed: False
- Counts: independent grid cases: 590, days with cases: 248
- Decided by: The t lies between -2 and 2, which the plan rules inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.958 (below 1), 248 cases (30 needed).
- Reading: Grid = rows 0,5,10,... of each window with a full 5-bar return inside it; the coin's drift is the mean 5-bar return over all grid bars of all its windows; the t uses a day-clustered standard error (deviations from the mean summed per UTC day, G/(G-1) correction); the plan's 'fewer than 100 is inconclusive' is applied as 'not observable' per the workflow's minimum-count rule.
- Size: unusual move +0.00 % (t 0.00, the cases of one day together: 866 days) per case over 5 bars, -0.011 of the coin's usual move (12.20 %); normal drift in its direction -0.71 %, total -0.71 %; 1630 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.958 (below 1), 248 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-04_lone-fall-continues_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-04_lone-fall-continues_1d`
Measure: `measure.py`
