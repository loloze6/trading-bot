---
plan: 133-01_high-funding-precedes-decline_1d
idea: 133-01_high-funding-precedes-decline
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of excess 5-bar return on forecast, non-overlapping grid: -0.000888026; day-clustered t of the slope: -1.33989 (threshold: day-clustered t >= 2 to confirm (with the check passing); t <= -2 to reject)
- Supporting check: mean excess 5-bar return on grid bars with forecast <= -10, below 0: 0.00913817, passed: False
- Counts: grid bars with a forecast below 0: 2291, distinct days of those bars: 352, grid bars: 4485, grid bars with forecast <= -10: 820, days (clusters) in the regression: 427
- Decided by: The slope's day-clustered t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -1.340 (below 1), 352 cases (30 needed).
- Reading: The regression is OLS with an intercept on all grid bars (positions 0,5,10,... of each window, needing a close 5 bars later in the same window); the t uses residual-times-centred-forecast sums per UTC day (cluster-robust, G/(G-1) correction); a supporting check with no bar at or below -10 counts as failed; the plan's minimums (100 negative-forecast grid bars, 30 days) give 'not observable'.
- Size: unusual move -0.39 % (t -1.11, the cases of one day together: 1028 days) per case over 5 bars, -0.032 of the coin's usual move (11.73 %); normal drift in its direction -0.48 %, total -0.87 %; 2517 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.340 (below 1), 352 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-01_high-funding-precedes-decline_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-01_high-funding-precedes-decline_1d`
Measure: `measure.py`
