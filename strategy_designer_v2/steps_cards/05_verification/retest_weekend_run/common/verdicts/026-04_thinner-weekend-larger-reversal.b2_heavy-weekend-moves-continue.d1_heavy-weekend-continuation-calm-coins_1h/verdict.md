---
plan: 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins_1h
idea: 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins
fit: exact
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of forecast/10 x (48h return minus normal 48h drift) over weekend bets, before costs: 0.0119269; t of the mean: 2.67779 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 100 cases)
- Supporting check: none
- Counts: cases: 937
- Decided by: The mean position-weighted unusual 48h move is positive with t >= 2 over at least 100 cases.
- Reading: The situation bar is read literally as the bar whose start + 1h is Monday 00:00 UTC (Sunday 23:00 start) with mean volume of its last 48 rows over the mean of the 120 rows before them > 1 and the forecast signed like the 48h close-to-close move; active bars without 168 prior rows in their window cannot be checked and are left out of the agreement; cases are active bars (one per coin and weekend) whose 48-bar return lies inside the window, with drift the mean of non-overlapping 48h returns over all windows of the coin.
- Size: unusual move +1.03 % (t 1.98, the cases of one day together: 333 days) per case over 48 bars, 0.132 of the coin's usual move (7.41 %); normal drift in its direction +0.12 %, total +1.14 %; 815 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins_1h.md`
Record: `steps_cards/04_backtest/retest_weekend_run/common/backtests/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins_1h`
Measure: `measure.py`
