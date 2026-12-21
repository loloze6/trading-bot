---
plan: 133-05.g1_funding-below-own-norm-rises_1d
idea: 133-05.g1_funding-below-own-norm-rises
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of 5-day excess return on funding_low forecast (non-overlapping grid): -4.44282e-05; slope t, day-clustered: -0.0883394 (threshold: slope > 0 with day-clustered t >= 2 confirms (with check); slope < 0 with t <= -2 rejects)
- Supporting check: mean excess 5-day return, upper half minus lower half of forecasts > 0: 0.00196248, passed: True
- Counts: distinct grid days with forecast > 0: 377, grid cases: 4556, grid cases with forecast > 0: 2128, distinct grid days: 427
- Decided by: The slope t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.088 (below 1), 2128 cases (30 needed).
- Reading: Grid = rows 0,5,10,... of each window with a full 5-bar return inside it; excess = return minus the coin's mean grid 5-day return over all its windows; OLS with intercept, slope t from residual x centred-forecast products summed per UTC day (cluster-robust, G/(G-1) correction); halves = forecast>0 cases pooled across coins, sorted by forecast, lower n//2 vs upper n//2 (middle case dropped if odd).
- Size: unusual move -0.39 % (t -1.13, the cases of one day together: 1125 days) per case over 5 bars, -0.020 of the coin's usual move (11.95 %); normal drift in its direction +0.65 %, total +0.26 %; 2652 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.088 (below 1), 2128 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-05.g1_funding-below-own-norm-rises_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g1_funding-below-own-norm-rises_1d`
Measure: `measure.py`
