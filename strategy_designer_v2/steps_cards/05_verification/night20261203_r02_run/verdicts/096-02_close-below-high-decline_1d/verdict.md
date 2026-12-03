---
plan: 096-02_close-below-high-decline_1d
idea: 096-02_close-below-high-decline
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2505 of 2505; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-day excess return on |standardised shadow| (in-regime, non-overlapping grid): 0.0002236; OLS slope t: 0.537757 (threshold: confirm: slope t <= -2 with supporting check passing; reject: slope t >= +2; otherwise inconclusive)
- Supporting check: mean of position x 3-day excess return > 0: -0.00076265, passed: False
- Counts: independent in-regime grid cases: 832
- Decided by: The slope's t lies between -2 and +2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.538 (below 1), 832 cases (30 needed).
- Reading: In-regime means regime_trend 'choppy' and regime_agitation 'calm' on the grid bar; the grid is rows 0, 3, 6, ... of each window with a full 3-bar forward return inside the window; the coin's mean 3-day return is the mean over that grid in all its windows; the position is postRebalance_current_allocation on the grid bar; the plan's 'fewer than 100 cases' minimum is treated as not observable per the workflow's rule.
- Size: unusual move -0.27 % (t -0.73, the cases of one day together: 489 days) per case over 3 bars, -0.024 of the coin's usual move (8.16 %); normal drift in its direction -0.22 %, total -0.49 %; 773 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.538 (below 1), 832 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/096-02_close-below-high-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/096-02_close-below-high-decline_1d`
Measure: `measure.py`
