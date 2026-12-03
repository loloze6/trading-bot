---
plan: 060-02.d2.d2_volume-growth-capitulation-rebound_1d
idea: 060-02.d2.d2_volume-growth-capitulation-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-day move of the bets: 0.000339027; t of the mean, cases summed per day: 0.0647921 (threshold: positive with t >= 2 (and check passing) confirms; t <= -2 rejects)
- Supporting check: correlation of forecast and unusual 5-day move over in-position grid cells: 0.0951121, passed: True
- Counts: cases: 1384, distinct days: 683, in-position cells: 1509
- Decided by: The t of the mean unusual move lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.065 (below 1), 1384 cases (30 needed).
- Reading: The situation is checked as recorded log volume ratio > 0 and 10-day return < 0 (recomputed from prices where not recorded), long side, with the falling profile left to the profile code as the Fidelity line states; a case is the first bet (forecast rise >= 2 points from its lowest level on its side since the last bet, from 0 after a flat or side change) in each 5-bar grid cell, its 5-bar return taken from that bet's close; the coin's mean 5-day return uses the 5-bar grid of all its windows; in-position cells are grid bars with a non-zero held allocation; the t is cluster-by-day; the plan's minimum counts (30 cases, 20 days) give 'not observable'.
- Size: unusual move +0.03 % (t 0.06, the cases of one day together: 683 days) per case over 5 bars, 0.012 of the coin's usual move (12.26 %); normal drift in its direction +0.61 %, total +0.65 %; 1384 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.065 (below 1), 1384 cases (30 needed)
Plan: `steps_cards/03_test_plan/night8_fallingcalm_run/plans/060-02.d2.d2_volume-growth-capitulation-rebound_1d.md`
Record: `steps_cards/04_backtest/night8_fallingcalm_run/common/backtests/060-02.d2.d2_volume-growth-capitulation-rebound_1d`
Measure: `measure.py`
