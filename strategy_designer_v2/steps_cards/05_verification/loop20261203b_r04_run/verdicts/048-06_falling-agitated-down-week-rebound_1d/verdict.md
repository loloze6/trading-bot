---
plan: 048-06_falling-agitated-down-week-rebound_1d
idea: 048-06_falling-agitated-down-week-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1213 of 1213; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 3-bar return (grid, forecast > 0): 0.00519554; t of weighted mean, same-day deviations summed: 0.872849 (threshold: confirm: > 0 with t >= 2 (and top-minus-bottom > 0); reject: < 0 with t <= -2)
- Supporting check: mean excess return, top half minus bottom half of forecast: -0.000835206, passed: False
- Counts: cases: 387, distinct days: 193
- Decided by: Inconclusive: the t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.873 (below 1), 387 cases (30 needed).
- Reading: Situation = raw scaled 7-day return below 0 (from last_history_value, else recomputed from closes inside the window) with forecast > 0, active bars whose sign cannot be computed left out; the weighted t sums each case's weighted deviation from the weighted mean per UTC day (clustered standard error with n/(n-1) correction); the top half is the floor(n/2) cases with the largest forecast (ties by time), the bottom half the rest; the coin's mean 3-bar return is taken on the same non-overlapping grid over all its windows.
- Size: unusual move +0.74 % (t 1.29, the cases of one day together: 235 days) per case over 3 bars, 0.087 of the coin's usual move (8.36 %); normal drift in its direction +0.31 %, total +1.05 %; 385 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.873 (below 1), 387 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/048-06_falling-agitated-down-week-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/048-06_falling-agitated-down-week-rebound_1d`
Measure: `measure.py`
