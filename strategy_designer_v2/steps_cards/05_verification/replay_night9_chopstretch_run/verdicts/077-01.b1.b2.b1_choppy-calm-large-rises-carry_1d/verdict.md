---
plan: 077-01.b1.b2.b1_choppy-calm-large-rises-carry_1d
idea: 077-01.b1.b2.b1_choppy-calm-large-rises-carry
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (338 of 338; 90 % needed).
Evidence:
- Main measure: mean unusual 7-bar move of long cases (return minus coin's normal 7-bar drift): 0.0286116; t of the mean, cases of one day taken together: 1.89104 (threshold: confirm: mean > 0 with t >= 2 (and correlation > 0); reject: mean < 0 with t <= -2)
- Supporting check: correlation of entry swing_rise post_pipeline_value with unusual move: -0.0583715, passed: False
- Counts: cases: 94, distinct days: 77
- Decided by: t lies between -2 and 2: inconclusive by the plan.
- Reading: Situation checked as the raw 14-day swing-scaled return (swing_rise last_history_value, recomputed from closes only where unrecorded) >= 2.0 with a positive forecast, the choppy-calm profile left to code; cases are long bets (forecast rise >= 2 points from its low since the last bet, from 0 after flat) kept once per 7-bar grid cell from each window's first row with the 7-bar return inside the window; drift is the coin's mean non-overlapping 7-bar return over all its windows; the day-clustered t sums deviations per UTC day with a G/(G-1) correction; the minimum counts (30 cases, 20 days) are applied as 'not observable'.
- Size: unusual move +2.86 % (t 1.90, the cases of one day together: 77 days) per case over 7 bars, 0.201 of the coin's usual move (12.93 %); normal drift in its direction +1.01 %, total +3.88 %; 94 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.891 (not below 1), 94 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_chopstretch_run/plans/077-01.b1.b2.b1_choppy-calm-large-rises-carry_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/backtests/077-01.b1.b2.b1_choppy-calm-large-rises-carry_1d`
Measure: `measure.py`
