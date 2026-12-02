---
plan: 077-01.b1.b2.b1_choppy-calm-large-rises-carry_1d
idea: 077-01.b1.b2.b1_choppy-calm-large-rises-carry
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (465 of 465; 90 % needed).
Evidence:
- Main measure: mean unusual 7-bar move of long cases (return minus coin's normal 7-bar drift): 0.0481771; t of the mean, cases of one day taken together: 2.4129 (threshold: confirm: mean > 0 with t >= 2 (and correlation > 0); reject: mean < 0 with t <= -2)
- Supporting check: correlation of entry swing_rise post_pipeline_value with unusual move: 0.0118378, passed: True
- Counts: cases: 123, distinct days: 88
- Decided by: Mean unusual move positive with t >= 2 and the supporting correlation above 0: the confirm rule.
- Reading: Situation checked as the raw 14-day swing-scaled return (swing_rise last_history_value, recomputed from closes only where unrecorded) >= 2.0 with a positive forecast, the choppy-calm profile left to code; cases are long bets (forecast rise >= 2 points from its low since the last bet, from 0 after flat) kept once per 7-bar grid cell from each window's first row with the 7-bar return inside the window; drift is the coin's mean non-overlapping 7-bar return over all its windows; the day-clustered t sums deviations per UTC day with a G/(G-1) correction; the minimum counts (30 cases, 20 days) are applied as 'not observable'.
- Size: unusual move +4.82 % (t 2.43, the cases of one day together: 88 days) per case over 7 bars, 0.351 of the coin's usual move (12.91 %); normal drift in its direction +0.58 %, total +5.40 %; 123 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/replay_night9_chopstretch_run/plans/077-01.b1.b2.b1_choppy-calm-large-rises-carry_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/common/backtests/077-01.b1.b2.b1_choppy-calm-large-rises-carry_1d`
Measure: `measure.py`
