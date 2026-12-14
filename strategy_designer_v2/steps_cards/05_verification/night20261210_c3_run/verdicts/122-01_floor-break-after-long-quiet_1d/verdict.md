---
plan: 122-01_floor-break-after-long-quiet_1d
idea: 122-01_floor-break-after-long-quiet
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (91 of 91; 90 % needed).
Evidence:
- Main measure: mean 5-bar unusual move in the short direction (vs normal drift), before costs: -0.00930258; t of the mean, cases clustered by day: -0.676119 (threshold: mean unusual move > 0 with t >= 2 confirms (with slope t >= 1); mean < 0 with t <= -2 rejects)
- Supporting check: OLS slope of unusual move on raw quiet_age (positive, t >= 1): -8.68985e-06, passed: False
- Counts: cases: 58, distinct days: 44, cases with quiet_age: 58
- Decided by: The main t lies between -2 and 2 (or cannot be computed), meeting neither confirm nor reject. No effect (common/verdicts.md): t in the idea's direction -0.676 (below 1), 58 cases (30 needed).
- Reading: Bars without 20 prior bars inside their window cannot show the floor break and are left out of the situation check; a case is the first short bet (forecast rise of >= 2 points on the short side) in each 5-bar grid cell from each window's first row, its return taken from that bet bar's close over 5 bars inside the window (cases without 5 bars left are dropped), not filtered further by regime; the t clusters cases by UTC day (deviations summed per day); the plan's 'fewer than 30 cases or fewer than 20 distinct days' is applied as the minimum counts, giving 'not observable'.
- Size: unusual move -0.93 % (t -0.68, the cases of one day together: 44 days) per case over 5 bars, -0.084 of the coin's usual move (11.88 %); normal drift in its direction -0.85 %, total -1.78 %; 58 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.676 (below 1), 58 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/122-01_floor-break-after-long-quiet_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/122-01_floor-break-after-long-quiet_1d`
Measure: `measure.py`
