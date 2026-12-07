---
plan: 104-01.b1.b1.e2_range-scaled-three-day-rise-continues_1d
idea: 104-01.b1.b1.e2_range-scaled-three-day-rise-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2143 of 2143; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-day forward return minus holding on the forecast, non-overlapping 3-bar grid, rising agitated bars: 0.000729806; slope t, day-clustered: 1.22663 (threshold: confirm: t >= 2 with supporting check passed; reject: t <= -2)
- Supporting check: mean 3-day excess return over holding on grid cases with forecast > 0: 0.00427451, passed: True
- Counts: grid cases with forecast > 0: 707, grid cases in the regime: 1373, windows with grid cases in the regime: 27, days with grid cases in the regime: 591
- Decided by: The slope's t is between -2 and 2.
- Reading: Holding is each coin's mean 3-day return over the non-overlapping grid of all its windows (all regimes); 'cases on the same day summed into one' is read as a day-clustered (sandwich) standard error of the slope with each day's score contributions summed; grid cases need a forecast and a forward return inside the window; the supporting check and all counts use in-regime grid cases; windows are counted by distinct window label.
- Size: unusual move +0.55 % (t 1.15, the cases of one day together: 444 days) per case over 3 bars, 0.075 of the coin's usual move (8.79 %); normal drift in its direction +0.41 %, total +0.96 %; 740 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.227 (not below 1), 27 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/104-01.b1.b1.e2_range-scaled-three-day-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/104-01.b1.b1.e2_range-scaled-three-day-rise-continues_1d`
Measure: `measure.py`
