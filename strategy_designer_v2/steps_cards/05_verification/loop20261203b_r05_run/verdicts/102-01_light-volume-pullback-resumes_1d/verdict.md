---
plan: 102-01_light-volume-pullback-resumes_1d
idea: 102-01_light-volume-pullback-resumes
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1525 of 1525; 90 % needed).
Evidence:
- Main measure: slope of excess 5-bar return on forecast (rising calm grid cases, forecast > 0): 0.000822178; OLS slope t, clustered by day: 1.32297 (threshold: slope t >= 2 (with forecast-weighted mean excess > 0) confirms; t <= -2 rejects)
- Supporting check: forecast-weighted mean excess 5-bar return > 0: 0.00868601, passed: True
- Counts: grid cases with a positive forecast: 303, distinct days: 159
- Decided by: The slope's t is between -2 and 2.
- Reading: Situation = bars whose raw component is recorded and nonzero and whose high is below the prior 9 bars' max (price check only where 9 prior in-window bars exist), side long = forecast > 0; grid = rows 0,5,10,... of each window with close 5 rows later in the same window; coin mean = mean of all its grid 5-bar returns over all windows; slope by OLS with intercept, t with standard errors clustered by UTC calendar day (CR1 correction); minimum read as not observable when cases < 40 or distinct days < 30.
- Size: unusual move -0.18 % (t -0.39, the cases of one day together: 281 days) per case over 5 bars, -0.042 of the coin's usual move (10.58 %); normal drift in its direction +0.85 %, total +0.67 %; 368 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.323 (not below 1), 303 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/102-01_light-volume-pullback-resumes_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/102-01_light-volume-pullback-resumes_1d`
Measure: `measure.py`
