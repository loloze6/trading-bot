---
plan: 133-06_one-day-underrun-bounces-back_1d
idea: 133-06_one-day-underrun-bounces-back
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of demeaned 2-bar forward return on forecast, pooled grid: 0.000193975; day-clustered OLS t: 1.75988 (threshold: slope > 0 with day-clustered t >= 2 (and check > 0) confirms; slope < 0 with t <= -2 rejects)
- Supporting check: forecast-weighted mean of coin minus others' 2-bar return, forecast > 0: 0.000352573, passed: True
- Counts: distinct days with forecast > 0 on the grid: 1689, grid cases: 14541, grid cases with forecast > 0: 7855
- Decided by: The slope's |t| is below 2.
- Reading: Grid is positions 0,2,4,... of each window with a full 2-bar forward return inside the window; the coin's mean 2-bar return is its mean over its grid returns of all windows; the slope is OLS with intercept on all grid bars (forecast 0 included) with a day-clustered sandwich standard error (factor G/(G-1)); the plan's 'fewer than 300 days' minimum is reported as not observable per the workflow rule.
- Size: unusual move +0.08 % (t 0.55, the cases of one day together: 3112 days) per case over 2 bars, 0.011 of the coin's usual move (7.59 %); normal drift in its direction +0.26 %, total +0.34 %; 8756 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.760 (not below 1), 7855 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-06_one-day-underrun-bounces-back_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-06_one-day-underrun-bounces-back_1d`
Measure: `measure.py`
