---
plan: 097-01_return-swing-widening-precedes-decline_1d
idea: 097-01_return-swing-widening-precedes-decline
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1184 of 1184; 90 % needed).
Evidence:
- Main measure: mean unusual 5-day move in the short direction per case: -0.00817889; t of the mean, cases of one day taken together: -0.810425 (threshold: confirm: positive with t >= 2 and supporting check passed; reject: negative with t <= -2; at least 30 distinct days with cases)
- Supporting check: Welch t of excess 5-day return, larger shorts minus forecast 0, rising calm grid bars: 0.268133, passed: False
- Counts: distinct days with cases: 167, cases: 217, grid bars with larger shorts: 114, grid bars at forecast 0: 346
- Decided by: The t of the unusual move lies between -2 and 2 (or cannot be computed). No effect (common/verdicts.md): t in the idea's direction -0.810 (below 1), 167 cases (30 needed).
- Reading: A case is the first short bet (forecast magnitude rising >= 2 from its lowest since the last bet, reset at flat) in rising calm per 5-bar grid cell of its window, its return taken from that bet's close over 5 bars inside the window, drift being the coin's mean non-overlapping 5-bar return over all its windows; the day-clustered standard error uses the summed per-day deviations with a D/(D-1) correction; fewer than 30 case days gives 'not observable'.
- Size: unusual move -0.82 % (t -0.81, the cases of one day together: 167 days) per case over 5 bars, -0.044 of the coin's usual move (11.09 %); normal drift in its direction -0.74 %, total -1.56 %; 217 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.810 (below 1), 167 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/097-01_return-swing-widening-precedes-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/097-01_return-swing-widening-precedes-decline_1d`
Measure: `measure.py`
