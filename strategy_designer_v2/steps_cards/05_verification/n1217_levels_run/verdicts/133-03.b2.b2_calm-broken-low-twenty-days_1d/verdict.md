---
plan: 133-03.b2.b2_calm-broken-low-twenty-days_1d
idea: 133-03.b2.b2_calm-broken-low-twenty-days
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (2276 of 2276; 90 % needed).
Evidence:
- Main measure: mean drift-adjusted 20-day short return per case: -0.00395182; t of the mean, same-day cases pooled: -0.243134 (threshold: t >= 2 confirms (with slope t >= 2); t <= -2 rejects)
- Supporting check: slope of drift-adjusted short return on forecast size at signal: -0.736963, passed: False
- Counts: cases: 296, distinct days: 219
- Decided by: The main measure's t lies between -2 and 2 and no reject rule is met, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.243 (below 1), 296 cases (30 needed).
- Reading: Situation bars are bars with a recorded positive broken_low raw value (close under a broken swing low) on which the detector's touch-count regime ('trending', N >= 3) is active, side short; a case is the first short bet (forecast magnitude rising >= 2 points from its low since the last bet) in each 20-bar grid cell of a window, its size is |forecast| at the signal, the drift is the coin's mean non-overlapping 20-bar return over all its windows, the main t pools same-day deviations, and the slope t is the ordinary least-squares t.
- Size: unusual move -0.40 % (t -0.24, the cases of one day together: 219 days) per case over 20 bars, -0.026 of the coin's usual move (23.80 %); normal drift in its direction -1.55 %, total -1.95 %; 296 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.243 (below 1), 296 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-03.b2.b2_calm-broken-low-twenty-days_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b2.b2_calm-broken-low-twenty-days_1d`
Measure: `measure.py`
