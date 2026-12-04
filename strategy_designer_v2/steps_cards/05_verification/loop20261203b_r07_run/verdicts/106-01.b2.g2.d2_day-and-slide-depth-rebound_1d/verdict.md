---
plan: 106-01.b2.g2.d2_day-and-slide-depth-rebound_1d
idea: 106-01.b2.g2.d2_day-and-slide-depth-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (970 of 970; 90 % needed).
Evidence:
- Main measure: slope of drift-removed 5-bar return on forecast size (day-clustered t): 0.00277439; day-clustered t: 2.58029 (threshold: confirm: slope > 0 with t >= 2 and mean excess > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean drift-removed 5-bar return of the cases: 0.00180777, passed: True
- Counts: cases: 370, distinct days: 276
- Decided by: The slope is positive with t >= 2 and the mean drift-removed return of the cases is above 0.
- Reading: Situation bars are down closes (close below the previous close in the window; on a window's first bar, a positive raw component) with a positive raw component where recorded and a positive forecast; a bet is a forecast rise of at least 2 points from its lowest positive level since the last bet (from 0 after a flat), the first bet of each 5-bar grid cell from each window's first row is the case, forecast size is the signal bar's forecast, drift is the coin's mean non-overlapping 5-bar return over all its windows, the slope is OLS with intercept and CR1 day-clustered errors, and the plan's minimum counts give 'not observable'.
- Size: unusual move +0.18 % (t 0.26, the cases of one day together: 276 days) per case over 5 bars, 0.020 of the coin's usual move (11.22 %); normal drift in its direction +0.94 %, total +1.12 %; 370 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.002188 on the check half (2022 onward) against +0.002774 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/106-01.b2.g2.d2_day-and-slide-depth-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.g2.d2_day-and-slide-depth-rebound_1d`
Measure: `measure.py`
