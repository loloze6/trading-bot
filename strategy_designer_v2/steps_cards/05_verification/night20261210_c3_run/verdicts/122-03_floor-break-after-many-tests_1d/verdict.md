---
plan: 122-03_floor-break-after-many-tests_1d
idea: 122-03_floor-break-after-many-tests
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (90 of 90; 90 % needed).
Evidence:
- Main measure: mean unusual 5-bar short move per case (drift removed): -0.00991149; t of the mean, cases of one day summed: -0.802188 (threshold: confirm: mean above 0 with t >= 2 and supporting check passing; reject: t <= -2; otherwise inconclusive)
- Supporting check: mean unusual short move, |forecast| above median minus at or below median: 0.00562355, passed: True
- Counts: cases: 65, distinct days: 49
- Decided by: The t of the mean unusual short move lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.802 (below 1), 65 cases (30 needed).
- Reading: The floor break is recomputed per window as close below the minimum low of the 20 prior bars of the same window, active bars whose 20 prior bars are not all in the window are left out of the agreement; a case is the first short bet (forecast rising in size by at least 2 points from its lowest short level since the last bet, reset to 0 when not short) in each 5-bar grid cell of its window, its 5-bar return taken from that bar's close inside the window, the drift is the coin's mean 5-bar return on the non-overlapping grid of all its windows, the t is the mean over a standard error with case deviations summed per UTC day, and the median split puts |forecast| above the median in the larger half and the rest in the smaller half.
- Size: unusual move -0.99 % (t -0.81, the cases of one day together: 49 days) per case over 5 bars, -0.101 of the coin's usual move (11.88 %); normal drift in its direction -0.82 %, total -1.81 %; 65 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.802 (below 1), 65 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/122-03_floor-break-after-many-tests_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/122-03_floor-break-after-many-tests_1d`
Measure: `measure.py`
