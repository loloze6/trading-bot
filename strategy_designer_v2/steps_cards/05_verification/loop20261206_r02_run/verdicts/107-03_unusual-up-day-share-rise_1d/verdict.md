---
plan: 107-03_unusual-up-day-share-rise_1d
idea: 107-03_unusual-up-day-share-rise
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1914 of 1914; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar forward return minus coin's mean 10-bar return on forecast, rising calm grid cases: 0.00190132; OLS t of slope: 1.47117 (threshold: confirm: t >= 2 on >= 100 cases (and supporting coefficient > 0); reject: t <= -2 on >= 100 cases)
- Supporting check: forecast coefficient with 20-bar past return as second regressor: 0.000286671, passed: True
- Counts: grid cases in rising calm: 299, grid cases in rising calm with forecast above 0: 185, cases in supporting regression: 240
- Decided by: The slope's t lies between -2 and 2.
- Reading: Situation bars are those whose raw 20-day minus 90-day up-close share (recorded, else recomputed from closes within the window) is above 0, on the long side; the coin's mean 10-bar return is the mean of its forward returns at grid positions 0, 10, 20, ... over all its windows regardless of regime; cases are rising-calm grid bars with a full 10-bar forward return inside the window and a recorded forecast; the plan's minimum counts lead to 'not observable' as the workflow requires; the supporting regression uses the cases that also have 20 past bars in the window.
- Size: unusual move +0.28 % (t 0.17, the cases of one day together: 176 days) per case over 10 bars, 0.012 of the coin's usual move (16.91 %); normal drift in its direction +1.74 %, total +2.02 %; 217 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.471 (not below 1), 185 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-03_unusual-up-day-share-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-03_unusual-up-day-share-rise_1d`
Measure: `measure.py`
