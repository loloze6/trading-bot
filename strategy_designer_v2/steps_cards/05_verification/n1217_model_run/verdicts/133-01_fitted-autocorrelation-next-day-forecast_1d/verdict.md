---
plan: 133-01_fitted-autocorrelation-next-day-forecast_1d
idea: 133-01_fitted-autocorrelation-next-day-forecast
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled slope of next-day return minus coin mean daily return on forecast: -4.04981e-05; OLS slope t: -1.30784 (threshold: confirm t >= 2 with the check passing; reject t <= -2; otherwise inconclusive)
- Supporting check: per-coin slope positive in at least 7 of the 12 coins: 5, passed: False
- Counts: bars with a non-zero forecast: 29457, coins: 12, coins with a positive slope: 5
- Decided by: The pooled slope's t lies between -2 and 2, which the plan rules inconclusive.
- Reading: A bar's situation and side are read from the sign of the component's raw value, which is the autocorrelation times the last move, and a missing raw value counts as disagreement; the slope is ordinary least squares with an intercept and its usual t; the coin's mean daily return is the mean of all its within-window next-day returns over all windows; a coin counts towards the minimum if it has at least one bar with a non-zero forecast; a coin whose slope cannot be computed (fewer than 3 bars, or a constant forecast) counts as not positive.
- Size: unusual move +0.01 % (t 0.19, the cases of one day together: 3613 days) per case over 1 bars, 0.006 of the coin's usual move (5.34 %); normal drift in its direction -0.00 %, total +0.01 %; 16568 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction -1.308 (below 1), 5 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/133-01_fitted-autocorrelation-next-day-forecast_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-01_fitted-autocorrelation-next-day-forecast_1d`
Measure: `measure.py`
