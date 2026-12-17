---
plan: 133-07_high-funding-demand-persists_1d
idea: 133-07_high-funding-demand-persists
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled slope of 7-bar excess return on forecast: 0.00064903; day-clustered OLS t: 1.32568 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: non-overlapping cases with a nonzero forecast: 3264, distinct days: 306, grid cases in regression: 3264
- Decided by: The slope has |t| < 2, which is neither a confirm nor a reject.
- Reading: Raw value read as prior 90-day mean minus today's funding (situation side = sign of -raw, every nonzero gap); grid at positions 0,7,14,... of each window with t+7 inside it, coin mean 7-bar return over that grid in all its windows, OLS with intercept on all grid cases, t from day-clustered (summed per day) standard errors with G/(G-1) correction, and the minimums counted on grid cases with nonzero forecast and their distinct days.
- Size: unusual move +0.49 % (t 1.32, the cases of one day together: 1046 days) per case over 7 bars, 0.029 of the coin's usual move (14.33 %); normal drift in its direction +0.02 %, total +0.50 %; 2822 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.326 (not below 1), 3264 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_funding_run/plans/133-07_high-funding-demand-persists_1d.md`
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-07_high-funding-demand-persists_1d`
Measure: `measure.py`
