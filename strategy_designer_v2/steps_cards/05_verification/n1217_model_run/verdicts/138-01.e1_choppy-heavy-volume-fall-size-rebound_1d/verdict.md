---
plan: 138-01.e1_choppy-heavy-volume-fall-size-rebound_1d
idea: 138-01.e1_choppy-heavy-volume-fall-size-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (672 of 672; 90 % needed).
Evidence:
- Main measure: slope of excess 2-bar return on forecast (post_pipeline_value): 0.00127969; slope t, case deviations summed per day: 1.74007 (threshold: confirm if t >= 2 (with mean excess > 0); reject if t <= -2; at least 30 independent case-days)
- Supporting check: mean excess 2-bar return of cases > 0: 0.0131141, passed: True
- Counts: independent case-days: 375, cases: 557
- Decided by: The slope's t is between -2 and 2.
- Reading: Cases are long bets (forecast rising at least 2 points from its lowest level since the last bet), the first bet in each 2-bar cell of each window's grid, regressed by OLS on post_pipeline_value with standard errors clustered by UTC day (CR1, G/(G-1)), the coin's mean 2-bar return taken on the non-overlapping grid of all its windows; the plan's 'fewer than 30 case-days' is reported as 'not observable' per the workflow's minimum-count rule, and situation bars that cannot be computed (first 20 bars of a window) are left out of the agreement.
- Size: unusual move +1.31 % (t 3.24, the cases of one day together: 375 days) per case over 2 bars, 0.166 of the coin's usual move (7.40 %); normal drift in its direction +0.32 %, total +1.64 %; 557 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.740 (not below 1), 375 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/138-01.e1_choppy-heavy-volume-fall-size-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/138-01.e1_choppy-heavy-volume-fall-size-rebound_1d`
Measure: `measure.py`
