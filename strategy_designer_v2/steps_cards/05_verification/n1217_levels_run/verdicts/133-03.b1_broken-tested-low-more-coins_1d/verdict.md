---
plan: 133-03.b1_broken-tested-low-more-coins_1d
idea: 133-03.b1_broken-tested-low-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-bar move, short direction, per case: 0.00629165; t of the mean, cases of one day summed: 1.81752 (threshold: confirm: mean > 0 with day-clustered t >= 2 over >= 30 cases and >= 20 days, slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: slope of unusual move on |forecast|: 0.00110033, passed: True
- Counts: cases: 1036, distinct days: 731
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation bars are read as the detector's regime 'trending' (its rule is touches >= 3; the detector's count is not recorded) with a recorded positive broken_low raw value (a swing-low level above the close), on the short side; a case is the first short bet (forecast magnitude rising >= 2 points from its lowest level since the last bet) in each 5-bar grid cell from each window's first row, its 5-bar return dropped if it leaves the window; the day-clustered t uses per-day summed deviations with a D/(D-1) correction; the slope is the OLS slope of the unusual move on |forecast| at the signal bar.
- Size: unusual move +0.63 % (t 1.82, the cases of one day together: 731 days) per case over 5 bars, 0.043 of the coin's usual move (11.99 %); normal drift in its direction -0.58 %, total +0.05 %; 1036 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.818 (not below 1), 1036 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-03.b1_broken-tested-low-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b1_broken-tested-low-more-coins_1d`
Measure: `measure.py`
