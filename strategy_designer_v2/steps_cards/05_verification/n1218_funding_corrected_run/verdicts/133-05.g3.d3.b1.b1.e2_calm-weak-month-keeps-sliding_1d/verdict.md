---
plan: 133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding_1d
idea: 133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (6577 of 6577; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar return on forecast, calm grid cases: 0.000353194; slope t, clustered by day: 0.389612 (threshold: slope t >= 2 with the check passing confirms; slope t <= -2 rejects)
- Supporting check: mean excess return, most negative third minus nearest-zero third: -0.0020001, passed: True
- Counts: grid cases with a nonzero forecast: 639, windows with such cases: 27, calm grid cases: 1163, days with cases: 253
- Decided by: The slope's t lies between -2 and 2.
- Reading: The situation check uses the scaled 20-day return below zero with a short forecast (the calm regime is left to the regime columns); a coin's mean 10-bar return is the mean of its 10-bar returns on the non-overlapping grid of all its windows; all calm grid cases (zero forecasts included) enter the regression and the thirds, which are taken by sorting the cases' forecasts with n//3 cases at each end; the slope t uses standard errors clustered by day (CR1); windows are counted by their names across coins.
- Size: unusual move +0.29 % (t 0.38, the cases of one day together: 430 days) per case over 10 bars, 0.022 of the coin's usual move (16.61 %); normal drift in its direction -0.80 %, total -0.51 %; 779 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +0.390 (below 1), 27 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3.d3.b1.b1.e2_calm-weak-month-keeps-sliding_1d`
Measure: `measure.py`
