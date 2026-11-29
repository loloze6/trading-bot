---
plan: 031-04.g2_sharp-daily-fall-reverses_1d
idea: 031-04.g2_sharp-daily-fall-reverses
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of next-day return minus coin mean on forecast (forecast > 0): 0.000273029; slope t, clustered by day: 1.86881 (threshold: confirm if slope t >= 2 and timing gain > 0; reject if t <= -2)
- Supporting check: book timing gain before costs (mean daily): 0.000374204, passed: True
- Counts: bars with forecast > 0: 27715, distinct days among them: 3287
- Decided by: The slope's t is between -2 and 2.
- Reading: The slope is an OLS with intercept and day-clustered (CR1) standard errors over bars with forecast > 0 that have a next bar in the same window, and the timing gain is the before-cost daily book (position after trade x next-bar return, averaged over coins per day) minus position x coin mean return.
- Size: unusual move +0.05 % (t 0.41, the cases of one day together: 2712 days) per case over 1 bars, 0.009 of the coin's usual move (5.44 %); normal drift in its direction +0.14 %, total +0.18 %; 17993 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.869 (not below 1), 3287 cases (30 needed)
Plan: `steps_cards/03_test_plan/night6_indecision_run/plans/031-04.g2_sharp-daily-fall-reverses_1d.md`
Record: `steps_cards/04_backtest/night6_indecision_run/common/backtests/031-04.g2_sharp-daily-fall-reverses_1d`
Measure: `measure.py`
