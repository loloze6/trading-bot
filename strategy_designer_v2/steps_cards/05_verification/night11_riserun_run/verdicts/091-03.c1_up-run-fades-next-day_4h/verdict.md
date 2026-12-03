---
plan: 091-03.c1_up-run-fades-next-day_4h
idea: 091-03.c1_up-run-fades-next-day
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 6-bar move in the short direction over the short-bet cases: 0.00351471; t of the mean, cases of one day taken together: 3.03295 (threshold: mean above 0 with t >= 2 confirms (with the check); t <= -2 rejects)
- Supporting check: mean unusual short move, runs >= 3 minus runs == 2 (Welch t -0.330): -0.000762853, passed: False
- Counts: cases: 5562, distinct days: 1830, cases with run of 3 or more: 579, cases with run of exactly 2: 4983
- Decided by: neither the confirm rule nor a reject rule is met
- Reading: a case is the first short bet (rise of |forecast| by >= 2 from its low since the last bet) in each 6-bar grid cell of a window, its run group read from up_run last_history_value at the case bar, the drift is the coin's mean non-overlapping 6-bar return over all its windows, and the day-clustered t uses the D/(D-1) correction; the falling market is the 360-bar price change in percent below -10, falling back on the recorded regime where 360 bars are not in the window.
- Size: unusual move +0.35 % (t 3.03, the cases of one day together: 1830 days) per case over 6 bars, 0.054 of the coin's usual move (5.34 %); normal drift in its direction -0.28 %, total +0.07 %; 5562 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.033 (not below 1), 579 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/091-03.c1_up-run-fades-next-day_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-03.c1_up-run-fades-next-day_4h`
Measure: `measure.py`
