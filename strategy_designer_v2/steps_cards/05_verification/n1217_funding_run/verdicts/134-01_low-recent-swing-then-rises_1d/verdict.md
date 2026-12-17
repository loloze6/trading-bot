---
plan: 134-01_low-recent-swing-then-rises_1d
idea: 134-01_low-recent-swing-then-rises
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled slope of 7-bar excess forward return on forecast: 7.99319e-05; OLS slope t, date-clustered SE: 0.0620597 (threshold: t (date-clustered) >= 2 to confirm, <= -2 to reject)
- Supporting check: mean excess 7-bar return >0 for positive forecasts and <0 for negative: -0.00242341, passed: False
- Counts: grid cases: 3280, distinct dates: 509, positive-forecast cases: 1745, negative-forecast cases: 1535
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.062 (below 1), 1535 cases (30 needed).
- Reading: Cases are every grid bar 0, 7, 14, ... of each window with a close 7 bars later in the same window, including zero-forecast bars; the coin's mean 7-bar return is the mean of its grid returns over all its windows; the slope is OLS with intercept and a date-clustered sandwich SE with the usual G/(G-1)*(N-1)/(N-K) correction; a shortfall of the plan's minimum counts is reported as not observable.
- Size: unusual move -0.90 % (t -1.57, the cases of one day together: 576 days) per case over 7 bars, -0.061 of the coin's usual move (14.15 %); normal drift in its direction +0.15 %, total -0.75 %; 918 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.062 (below 1), 1535 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_funding_run/plans/134-01_low-recent-swing-then-rises_1d.md`
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/134-01_low-recent-swing-then-rises_1d`
Measure: `measure.py`
