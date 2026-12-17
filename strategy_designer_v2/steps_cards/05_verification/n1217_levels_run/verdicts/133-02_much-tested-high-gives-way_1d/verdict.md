---
plan: 133-02_much-tested-high-gives-way_1d
idea: 133-02_much-tested-high-gives-way
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 5-bar return after a long bet (vs coin's mean 5-bar return): -0.00236599; t of the mean, cases of one day pooled: -0.537297 (threshold: confirm: mean > 0 with day-pooled t >= 2 and supporting check passed; reject: mean < 0 with t <= -2)
- Supporting check: mean excess return, cases with tests above median minus at or below median: 0.0011619, passed: True
- Counts: independent cases: 781, distinct days: 625
- Decided by: The day-pooled t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.537 (below 1), 781 cases (30 needed).
- Reading: A case is the first long bet (forecast rise of >= 2 points from its trough since the last bet, from 0 after flat) in each 5-bar grid cell of a window, its return taken from the bet bar's close over 5 bars, minus the coin's mean 5-bar return on the non-overlapping grid of all its windows; the day-pooled t uses per-day summed deviations with a D/(D-1) correction; proximity in the situation check was recomputed from highs, with the detector's regime standing in where a window lacked 90 bars of history; missing minimum counts give 'not observable'.
- Size: unusual move -0.24 % (t -0.54, the cases of one day together: 625 days) per case over 5 bars, -0.013 of the coin's usual move (11.99 %); normal drift in its direction +0.65 %, total +0.42 %; 781 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.537 (below 1), 781 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-02_much-tested-high-gives-way_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-02_much-tested-high-gives-way_1d`
Measure: `measure.py`
