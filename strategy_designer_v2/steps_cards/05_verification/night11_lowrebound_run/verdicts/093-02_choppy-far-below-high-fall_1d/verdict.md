---
plan: 093-02_choppy-far-below-high-fall_1d
idea: 093-02_choppy-far-below-high-fall
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of drift-removed 5-day forward return on the dist_high forecast: 0.00161903; slope t, day-clustered: 1.51552 (threshold: confirm: slope > 0 with t >= 2 and supporting difference negative; reject: slope < 0 with t <= -2)
- Supporting check: most-negative third minus nearest-0 third, drift-removed 5-day return (Welch t): -2.04501, passed: True
- Counts: grid cases: 1140, distinct days: 408
- Decided by: the slope's t lies between -2 and 2
- Reading: choppy profile read as the config's strategy regime 'unknown'; drift is the coin's mean 5-bar return over all grid cells of all its windows; the slope t uses day-clustered (CR1) standard errors; the thirds are the n//3 cases with the lowest forecast and the n//3 with the highest (nearest 0), ties kept in record order.
- Size: unusual move +0.08 % (t 0.18, the cases of one day together: 864 days) per case over 5 bars, 0.004 of the coin's usual move (12.57 %); normal drift in its direction -0.66 %, total -0.58 %; 1391 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.516 (not below 1), 1140 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_lowrebound_run/plans/093-02_choppy-far-below-high-fall_1d.md`
Record: `steps_cards/04_backtest/night11_lowrebound_run/backtests/093-02_choppy-far-below-high-fall_1d`
Measure: `measure.py`
