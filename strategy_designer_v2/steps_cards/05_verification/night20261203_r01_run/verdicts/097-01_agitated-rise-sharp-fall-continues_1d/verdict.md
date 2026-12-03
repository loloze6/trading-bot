---
plan: 097-01_agitated-rise-sharp-fall-continues_1d
idea: 097-01_agitated-rise-sharp-fall-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1834 of 1834; 90 % needed).
Evidence:
- Main measure: mean unusual 10-bar move per short case (short-signed, before costs): 0.0132156; t of the mean, cases clustered by day: 1.2167 (threshold: confirm: mean > 0 with day-clustered t >= 2 and deeper half minus shallower half > 0; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move, deeper half minus shallower half of |forecast|: -0.0174455, passed: False
- Counts: cases: 360, distinct days: 251
- Decided by: Inconclusive: the t of the mean unusual move lies between -2 and 2.
- Reading: Cases are the first short bet (forecast deepening by >= 2 points from its lowest short level since the last bet) in each 10-bar grid cell from each window's first row, dropped when the 10-bar return leaves the window; drift is the coin's mean non-overlapping 10-bar return over all its windows; t clusters cases by UTC day with a G/(G-1) correction; the deeper half is |forecast| >= median and the shallower half < median; and below the plan's minimum counts the status is 'not observable' as the workflow requires.
- Size: unusual move +1.32 % (t 1.22, the cases of one day together: 251 days) per case over 10 bars, 0.060 of the coin's usual move (15.04 %); normal drift in its direction -1.46 %, total -0.14 %; 360 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.217 (not below 1), 360 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/097-01_agitated-rise-sharp-fall-continues_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/097-01_agitated-rise-sharp-fall-continues_1d`
Measure: `measure.py`
