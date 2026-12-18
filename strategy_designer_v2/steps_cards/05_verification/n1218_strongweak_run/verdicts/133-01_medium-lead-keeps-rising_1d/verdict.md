---
plan: 133-01_medium-lead-keeps-rising_1d
idea: 133-01_medium-lead-keeps-rising
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean 14-bar excess return: 0.0121013; t of the weighted mean, same-date cells summed: 0.810888 (threshold: > 0 with t >= 2 (and slope > 0) to confirm; < 0 with t <= -2 to reject)
- Supporting check: OLS slope of excess return on forecast: 0.000999205, passed: True
- Counts: grid cells with forecast > 0: 861, distinct dates: 225
- Decided by: The t of the forecast-weighted mean excess return is between -2 and 2 (or undefined). No effect (common/verdicts.md): t in the idea's direction +0.811 (below 1), 225 cases (30 needed).
- Reading: Normal drift is each coin's mean 14-bar return over all its non-overlapping grid cells in all windows. The t of the forecast-weighted mean uses a date-clustered standard error, sqrt(G/(G-1) * sum over dates of (sum of f*(excess-mean))^2) / sum(f). Following the workflow, the plan's minimum counts, if not reached, give 'not observable'.
- Size: unusual move -0.46 % (t -0.63, the cases of one day together: 947 days) per case over 14 bars, -0.026 of the coin's usual move (20.61 %); normal drift in its direction +2.20 %, total +1.74 %; 1293 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.811 (below 1), 225 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-01_medium-lead-keeps-rising_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-01_medium-lead-keeps-rising_1d`
Measure: `measure.py`
