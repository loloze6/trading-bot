---
plan: 114-02.b2_month-start-volume-three-day-lift_1d
idea: 114-02.b2_month-start-volume-three-day-lift
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of 3-day excess return on the same-weekday volume ratio, first-of-month bars: 0.00920525; date-clustered OLS slope t: 1.75572 (threshold: slope t >= 2 confirms (with positive check); t <= -2 rejects; else inconclusive)
- Supporting check: position-weighted mean excess 3-day return: 0.00690978, passed: True
- Counts: first-of-month cases: 924, distinct dates: 124
- Decided by: Inconclusive rule: the slope's t lies between -2 and 2.
- Reading: Cases are every 1st-of-month bar (UTC date) with a recorded wd_vol ratio and a close 3 bars later in the same window (they never overlap, so no grid is applied); the coin's mean 3-day return is taken on the non-overlapping 0,3,6,... grid of all its windows; the slope comes from OLS with intercept and date-clustered (CR1) standard errors; the check is sum(allocation x excess)/sum(allocation) on those bars.
- Size: unusual move +0.72 % (t 1.00, the cases of one day together: 123 days) per case over 3 bars, 0.076 of the coin's usual move (9.00 %); normal drift in its direction +0.36 %, total +1.08 %; 864 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.756 (not below 1), 924 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-02.b2_month-start-volume-three-day-lift_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.b2_month-start-volume-three-day-lift_1d`
Measure: `measure.py`
