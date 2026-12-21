---
plan: 133-02.c1.c1_falling-calm-broad-fall-continues_1d
idea: 133-02.c1.c1_falling-calm-broad-fall-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (2394 of 2394; 90 % needed).
Evidence:
- Main measure: mean unusual 10-bar move after short bets, signed for a short: -0.00334881; t of the mean, cases of one day summed: -0.309606 (threshold: confirm: mean > 0 with t >= 2 and check passed; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move upper |forecast| half minus lower half: 0.0306222, passed: True
- Counts: cases: 507, distinct days: 209
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.310 (below 1), 507 cases (30 needed).
- Reading: Own 3-day fall recomputed from closes inside each window and the others' down share read from broad_fall's last_history_value (+0.5), else recomputed from other_close columns, with active bars whose 3-day look-back falls before the window's first row left out of the agreement; a case is the first short bet (|forecast| rising at least 2 points from its lowest short level since the last bet) in each 10-bar grid cell from each window's first row, measured from that bar's close over 10 bars, drift is the coin's mean non-overlapping 10-bar return over all its windows, the day-clustered t uses sqrt(J/(J-1)·Σ_day(Σ deviations)²)/n, and the split puts |post_pipeline_value| above the median in the upper half.
- Size: unusual move -0.33 % (t -0.31, the cases of one day together: 209 days) per case over 10 bars, -0.020 of the coin's usual move (16.47 %); normal drift in its direction -0.65 %, total -0.98 %; 507 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.310 (below 1), 507 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-02.c1.c1_falling-calm-broad-fall-continues_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-02.c1.c1_falling-calm-broad-fall-continues_1d`
Measure: `measure.py`
