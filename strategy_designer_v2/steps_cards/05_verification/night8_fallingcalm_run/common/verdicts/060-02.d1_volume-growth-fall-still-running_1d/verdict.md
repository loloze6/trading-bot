---
plan: 060-02.d1_volume-growth-fall-still-running_1d
idea: 060-02.d1_volume-growth-fall-still-running
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of 5-day excess forward return on vol_growth post_pipeline_value: 0.000291069; OLS slope t: 1.73445 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 100 cases)
- Supporting check: none
- Counts: cases: 3246
- Decided by: The slope's t lies between -2 and 2 over at least 100 cases.
- Reading: The grid is positions 0,5,10,... of each window keeping only cells with a full 5-bar forward return inside the window, the coin's mean 5-day return is taken over all those grid cells of all its windows, and the 20-day-return situation is recomputed from closes with the recorded regime standing in on each window's first 20 bars.
- Size: unusual move +0.82 % (t 3.04, the cases of one day together: 1201 days) per case over 5 bars, 0.063 of the coin's usual move (12.26 %); normal drift in its direction -0.14 %, total +0.67 %; 2746 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.734 (not below 1), 3246 cases (30 needed)
Plan: `steps_cards/03_test_plan/night8_fallingcalm_run/plans/060-02.d1_volume-growth-fall-still-running_1d.md`
Record: `steps_cards/04_backtest/night8_fallingcalm_run/common/backtests/060-02.d1_volume-growth-fall-still-running_1d`
Measure: `measure.py`
