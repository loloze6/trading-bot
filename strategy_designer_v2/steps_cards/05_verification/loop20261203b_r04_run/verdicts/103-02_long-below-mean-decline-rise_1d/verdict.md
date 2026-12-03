---
plan: 103-02_long-below-mean-decline-rise_1d
idea: 103-02_long-below-mean-decline-rise
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1933 of 1933; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-day return on forecast, pooled: -0.000575948; OLS slope t: -0.774097 (threshold: positive slope with t >= 2 confirms; negative slope with t <= -2 rejects)
- Supporting check: none
- Counts: independent 5-bar cases: 371, distinct dates: 171
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.774 (below 1), 371 cases (30 needed).
- Reading: Situation = raw MovingAverageAgeComponent(200) value below 0 (close below its 200-day SMA) with a long forecast, falling back to the sign of its post-pipeline value where the raw value is missing; cases are all grid bars with forecast > 0 (no extra regime filter), the coin's mean 5-day return is taken over the non-overlapping 5-bar grid of all its windows, the slope's t is the ordinary OLS t, and 'independent cases' are the grid cases with distinct dates counted on their UTC calendar day.
- Size: unusual move -0.02 % (t -0.02, the cases of one day together: 115 days) per case over 5 bars, 0.010 of the coin's usual move (10.77 %); normal drift in its direction +0.45 %, total +0.44 %; 136 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.774 (below 1), 371 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/103-02_long-below-mean-decline-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/103-02_long-below-mean-decline-rise_1d`
Measure: `measure.py`
