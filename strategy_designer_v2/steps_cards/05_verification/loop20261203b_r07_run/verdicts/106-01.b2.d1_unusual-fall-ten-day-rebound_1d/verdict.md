---
plan: 106-01.b2.d1_unusual-fall-ten-day-rebound_1d
idea: 106-01.b2.d1_unusual-fall-ten-day-rebound
fit: exact
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (970 of 970; 90 % needed).
Evidence:
- Main measure: slope of the 10-bar unusual move on the forecast (cases: forecast > 0 on the 10-bar grid): 0.0113758; slope t, day-clustered standard errors: 2.5031 (threshold: slope t >= 2 confirms (with mean unusual move > 0); slope t <= -2 rejects)
- Supporting check: mean unusual 10-bar move over the cases > 0: 0.0206997, passed: True
- Counts: cases: 70, distinct days: 56
- Decided by: The plan's minimum of 100 cases on at least 40 distinct days is not reached (70 cases on 56 days).
- Reading: Down day read as the raw scaled_fall value < 0 (close-to-close return where it is missing); the coin's mean 10-bar return is the mean over all its non-overlapping grid returns across windows; the regression has an intercept and the slope t uses day-clustered sandwich errors with the G/(G-1)*(N-1)/(N-K) correction; a day is the UTC date of the case's bar; the plan's 100 cases / 40 days minimum is applied as 'not observable'.
- Size: unusual move +0.16 % (t 0.14, the cases of one day together: 172 days) per case over 10 bars, 0.003 of the coin's usual move (15.04 %); normal drift in its direction +1.79 %, total +1.95 %; 216 cases
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/106-01.b2.d1_unusual-fall-ten-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.d1_unusual-fall-ten-day-rebound_1d`
Measure: `measure.py`
