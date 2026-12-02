---
plan: 077-01.b1_swing-rise-carry-more-coins_1d
idea: 077-01.b1_swing-rise-carry-more-coins
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (465 of 465; 90 % needed).
Evidence:
- Main measure: mean unusual 7-day move per case (return minus coin's normal 7-day drift): 0.0481771; t of the mean, cases of one day taken together: 2.4129 (threshold: mean > 0 with day-clustered t >= 2 to confirm; mean < 0 with t <= -2 to reject; at least 30 days with cases)
- Supporting check: mean unusual move of cases at/above median forecast minus below median: 0.016361, passed: True
- Counts: days with cases: 88, cases: 123
- Decided by: Mean unusual move above 0 with t >= 2 over at least 30 days with cases, and the larger-forecast cases show the larger mean unusual move.
- Reading: A case is the first long bet (forecast rise >= 2 from its lowest level since the last bet, reset at flat) in each 7-bar grid cell of its window, kept only on choppy-calm bars per the record's regime columns and only when 7 bars follow in the window, with the drift the mean of the coin's non-overlapping 7-bar returns over all its windows and the day-clustered t using a D/(D-1) correction.
- Size: unusual move +4.82 % (t 2.43, the cases of one day together: 88 days) per case over 7 bars, 0.351 of the coin's usual move (12.91 %); normal drift in its direction +0.58 %, total +5.40 %; 123 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/replay_night9_chopstretch_run/plans/077-01.b1_swing-rise-carry-more-coins_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/common/backtests/077-01.b1_swing-rise-carry-more-coins_1d`
Measure: `measure.py`
