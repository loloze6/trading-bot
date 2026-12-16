---
plan: 133-03.e2.e1_up-volume-share-ten-day-rise_1d
idea: 133-03.e2.e1_up-volume-share-ten-day-rise
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1808 of 1808; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar forward return on forecast, in-regime 10-bar grid: 0.00313563; slope t (day-clustered): 1.38864 (threshold: confirm: slope > 0 with t >= 2 and check passes; reject: slope < 0 with t <= -2)
- Supporting check: mean excess 10-bar return of grid cases with forecast > 0: 0.0119993, passed: True
- Counts: in-regime grid cases: 301, in-regime grid cases with forecast above 0: 164, days: 132
- Decided by: The slope's t lies between -2 and 2.
- Reading: Grid at positions 0,10,20,... of each window keeping only bars whose regime_trend is rising and regime_agitation calm with a 10-bar forward return inside the window, the coin's mean 10-bar return taken on the same grid over all its bars and windows, and the slope's t computed as OLS with a day-clustered standard error (each day's score contributions summed, G/(G-1) correction).
- Size: unusual move +1.60 % (t 1.21, the cases of one day together: 201 days) per case over 10 bars, 0.104 of the coin's usual move (17.10 %); normal drift in its direction +1.79 %, total +3.40 %; 258 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.389 (not below 1), 164 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03.e2.e1_up-volume-share-ten-day-rise_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e2.e1_up-volume-share-ten-day-rise_1d`
Measure: `measure.py`
