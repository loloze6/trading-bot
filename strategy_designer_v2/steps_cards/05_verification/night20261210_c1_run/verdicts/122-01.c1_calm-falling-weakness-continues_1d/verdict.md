---
plan: 122-01.c1_calm-falling-weakness-continues_1d
idea: 122-01.c1_calm-falling-weakness-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (4387 of 4387; 90 % needed).
Evidence:
- Main measure: weighted mean excess short gain over 20 bars (|forecast|-weighted, minus normal drift): -0.0211447; t of the weighted mean (days clustered): -0.580034 (threshold: confirm: mean > 0 with t >= 2 and every leave-one-window-out mean > 0; reject: mean < 0 with t <= -2; at least 30 cases)
- Supporting check: every leave-one-window-out weighted mean > 0: -0.0351689, passed: False
- Counts: cases: 203, days: 71
- Decided by: The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.580 (below 1), 203 cases (30 needed).
- Reading: Cases are the grid start bars (positions 0, 20, 40, ... of each window, with a full 20-bar forward return) whose forecast is below 0; each coin's normal drift is its mean 20-bar return on that grid over all its windows; the t uses a day-clustered standard error of the weighted mean (weighted deviations summed per day); leave-one-window-out drops one window label across all coins with the drift kept fixed; the plan's under-30-cases rule is reported as not observable.
- Size: unusual move -0.64 % (t -0.34, the cases of one day together: 228 days) per case over 20 bars, -0.016 of the coin's usual move (26.46 %); normal drift in its direction -3.13 %, total -3.77 %; 343 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.580 (below 1), 203 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c1_run/plans/122-01.c1_calm-falling-weakness-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/122-01.c1_calm-falling-weakness-continues_1d`
Measure: `measure.py`
