---
plan: 123-03_lower-highs-delayed-fall_1d
idea: 123-03_lower-highs-delayed-fall
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1323 of 1323; 90 % needed).
Evidence:
- Main measure: slope t of 6-bar excess fall on |forecast| (day-clustered): 0.000578902; slope t, day-clustered: 0.315619 (threshold: t >= 2 confirms (with mean excess fall > 0); t <= -2 rejects; at least 30 cases on at least 20 distinct days)
- Supporting check: mean excess fall over all cases > 0: -0.00612515, passed: False
- Counts: cases: 234, distinct days: 102
- Decided by: Slope t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.316 (below 1), 234 cases (30 needed).
- Reading: Cases are grid bars (positions 0, 6, 12, ... of each window) with forecast below 0 and a full 6-bar return inside the window, drift is the coin's mean 6-bar return on the same grid over all its windows, and 'cases on the same day summed together' is read as an OLS slope (with intercept) whose standard error is clustered by UTC day (residual scores summed per day, CR1 correction).
- Size: unusual move -0.53 % (t -0.63, the cases of one day together: 249 days) per case over 6 bars, -0.043 of the coin's usual move (12.99 %); normal drift in its direction -0.72 %, total -1.25 %; 424 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.316 (below 1), 234 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/123-03_lower-highs-delayed-fall_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/123-03_lower-highs-delayed-fall_1d`
Measure: `measure.py`
