---
plan: 133-02_low-funding-gap-then-rises_1d
idea: 133-02_low-funding-gap-then-rises
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of the 7-bar excess return on the forecast, non-overlapping grid: -0.000228414; t of slope, clustered by date: -0.347151 (threshold: confirm if slope > 0 with t >= 2 and the supporting check passes; reject if slope < 0 with t <= -2; otherwise inconclusive)
- Supporting check: mean excess 7-bar return of the top quarter of positive forecasts > 0: 0.00969712, passed: True
- Counts: grid cases with a positive forecast: 1619, distinct dates of grid cases with a positive forecast: 256, grid cases (all): 3264, grid cases in the top quarter of positive forecasts: 405
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.347 (below 1), 256 cases (30 needed).
- Reading: The regression uses every grid bar (forecast 0 included) with an intercept and a date-clustered (CR1) slope t; the coin's mean 7-bar return is taken over its grid returns of all its windows; the top quarter of positive forecasts is the grid bars whose positive forecast is at or above the 75th percentile of the positive forecasts; the plan's 'inconclusive' for too few cases is reported as 'not observable' per the workflow.
- Size: unusual move -0.21 % (t -0.45, the cases of one day together: 946 days) per case over 7 bars, -0.014 of the coin's usual move (14.33 %); normal drift in its direction +0.66 %, total +0.46 %; 2113 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.347 (below 1), 256 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_funding_run/plans/133-02_low-funding-gap-then-rises_1d.md`
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-02_low-funding-gap-then-rises_1d`
Measure: `measure.py`
