---
plan: 133-01.c1_heavy-volume-upper-sweep-continues_4h
idea: 133-01.c1_heavy-volume-upper-sweep-continues
fit: exact
status: no effect
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 3-bar excess return after sweep-bar bets: 0.00022425; t of the mean, cases of one day summed together: 0.436748 (threshold: confirm: mean excess > 0 with day-clustered t >= 2 and upper half above lower half; reject: mean excess < 0 with t <= -2; else inconclusive; at least 100 cases on 80 days)
- Supporting check: upper-half minus lower-half mean excess (split at median forecast): 0.0014689, passed: True
- Counts: cases: 14991, distinct days: 3158
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.437 (below 1), 14991 cases (30 needed).
- Reading: A case is a long bet in the holding-period sense (forecast up by at least 2 from its lowest long level since the last bet, from 0 after a flat bar) on a recomputed sweep bar, the first such per 3-bar cell counted from each window's first row; the t is the mean over a day-clustered standard error (deviations summed per UTC day of the bar's timestamp, with a G/(G-1) correction); the median split puts forecasts above the median in the upper half and the rest in the lower half.
- Size: unusual move +0.03 % (t 0.50, the cases of one day together: 3182 days) per case over 3 bars, 0.003 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.11 %; 15102 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.437 (below 1), 14991 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1_heavy-volume-upper-sweep-continues_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1_heavy-volume-upper-sweep-continues_4h`
Measure: `measure.py`
