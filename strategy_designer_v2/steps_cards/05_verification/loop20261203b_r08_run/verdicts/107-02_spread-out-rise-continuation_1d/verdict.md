---
plan: 107-02_spread-out-rise-continuation_1d
idea: 107-02_spread-out-rise-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (436 of 436; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar return on forecast (rising calm grid cells): 0.00348394; slope t, day-clustered: 1.80004 (threshold: confirm if t >= 2 with the supporting check passing; reject if t <= -2; otherwise inconclusive)
- Supporting check: forecast-weighted mean excess 10-bar return above 0: 0.0415556, passed: True
- Counts: independent grid cells in the regime with a forecast above 0: 40, days of those cells: 33, grid cells in the regime: 248, days of grid cells in the regime: 115
- Decided by: The slope's t is between -2 and 2, the plan's inconclusive rule.
- Reading: Situation bars are those with a raw steady_rise value above 0 and a positive forecast; grid cells are rows 0, 10, 20, ... of each window with a full 10-bar forward return, the coin's mean 10-bar return is taken over all its grid cells in all windows, the regression is OLS with an intercept on all rising-calm cells (forecast 0 included) with day-clustered standard errors (cases on the same UTC day as one cluster), and the minimum of 30 counts (coin, window, grid) cells in the regime with forecast above 0.
- Size: unusual move +0.10 % (t 0.05, the cases of one day together: 73 days) per case over 10 bars, 0.008 of the coin's usual move (15.20 %); normal drift in its direction +1.42 %, total +1.52 %; 75 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.800 (not below 1), 33 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r08_run/plans/107-02_spread-out-rise-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r08_run/backtests/107-02_spread-out-rise-continuation_1d`
Measure: `measure.py`
