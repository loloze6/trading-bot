---
plan: 077-01.b1_swing-rise-carry-more-coins_1d
idea: 077-01.b1_swing-rise-carry-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (338 of 338; 90 % needed).
Evidence:
- Main measure: mean unusual 7-day move per case (return minus coin's normal 7-day drift): 0.0286116; t of the mean, cases of one day taken together: 1.89104 (threshold: mean > 0 with day-clustered t >= 2 to confirm; mean < 0 with t <= -2 to reject; at least 30 days with cases)
- Supporting check: mean unusual move of cases at/above median forecast minus below median: -0.0224983, passed: False
- Counts: days with cases: 77, cases: 94
- Decided by: The t of the mean unusual move lies between -2 and 2.
- Reading: A case is the first long bet (forecast rise >= 2 from its lowest level since the last bet, reset at flat) in each 7-bar grid cell of its window, kept only on choppy-calm bars per the record's regime columns and only when 7 bars follow in the window, with the drift the mean of the coin's non-overlapping 7-bar returns over all its windows and the day-clustered t using a D/(D-1) correction.
- Size: unusual move +2.86 % (t 1.90, the cases of one day together: 77 days) per case over 7 bars, 0.201 of the coin's usual move (12.93 %); normal drift in its direction +1.01 %, total +3.88 %; 94 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.891 (not below 1), 77 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_chopstretch_run/plans/077-01.b1_swing-rise-carry-more-coins_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/backtests/077-01.b1_swing-rise-carry-more-coins_1d`
Measure: `measure.py`
