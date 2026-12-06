---
plan: 106-01.b2.g1_down-day-ten-day-range-floor_1d
idea: 106-01.b2.g1_down-day-ten-day-range-floor
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (635 of 635; 90 % needed).
Evidence:
- Main measure: least-squares slope of cases' excess 3-bar return on forecast: 0.00130337; OLS slope t: 1.17194 (threshold: confirm: slope > 0 with t >= 2 and mean excess > 0; reject: slope < 0 with t <= -2; fewer than 30 cases: not observable)
- Supporting check: mean excess 3-bar return of the cases > 0: 0.00866028, passed: True
- Counts: cases: 190
- Decided by: The slope's t lies between -2 and 2.
- Reading: Situation = down day (close below previous close in the record, first bar of each window left out of the check) with the raw 10-day range position below 0 (lower half), long side; the coin's mean 3-bar return is the mean over the non-overlapping grid (positions 0,3,6,... with t+3 inside the window) of all its windows, and the slope's t is the ordinary least-squares t on the cases.
- Size: unusual move +0.69 % (t 1.19, the cases of one day together: 270 days) per case over 3 bars, 0.078 of the coin's usual move (8.56 %); normal drift in its direction +0.54 %, total +1.22 %; 347 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.172 (not below 1), 190 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/106-01.b2.g1_down-day-ten-day-range-floor_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.g1_down-day-ten-day-range-floor_1d`
Measure: `measure.py`
