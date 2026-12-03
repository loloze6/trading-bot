---
plan: 097-01.b1_sharp-fall-continues-more-coins_1d
idea: 097-01.b1_sharp-fall-continues-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1834 of 1834; 90 % needed).
Evidence:
- Main measure: mean short-direction unusual 10-bar move per short bet: 0.0132156; t of the mean, cases grouped by day: 1.2167 (threshold: confirm: mean > 0 with day-grouped t >= 2 and slope check passed; reject: mean < 0 with t <= -2)
- Supporting check: slope of unusual move on |forecast| (OLS t >= 1): -0.00182886, passed: False
- Counts: cases: 360, distinct days: 251
- Decided by: Main t is between -2 and 2, which the plan calls inconclusive.
- Reading: A case is the first short bet (forecast size rising >= 2 points from its lowest short level since the last bet) in each 10-bar grid cell of a window, with no extra regime filter since the forecast is already flat outside it; the main t uses day-clustered deviations, the slope t is the ordinary OLS t, and too few cases give 'not observable'.
- Size: unusual move +1.32 % (t 1.22, the cases of one day together: 251 days) per case over 10 bars, 0.060 of the coin's usual move (15.04 %); normal drift in its direction -1.46 %, total -0.14 %; 360 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.217 (not below 1), 360 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/097-01.b1_sharp-fall-continues-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/097-01.b1_sharp-fall-continues-more-coins_1d`
Measure: `measure.py`
