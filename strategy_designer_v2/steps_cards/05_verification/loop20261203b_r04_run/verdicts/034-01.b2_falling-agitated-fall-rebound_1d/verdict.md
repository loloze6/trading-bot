---
plan: 034-01.b2_falling-agitated-fall-rebound_1d
idea: 034-01.b2_falling-agitated-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: slope of excess next-bar return on the forecast (forecast > 0 bars): 0.000319758; slope t (day-clustered): 1.11671 (threshold: slope t >= 2 (with forecast-weighted mean excess > 0) confirms; t <= -2 rejects; at least 30 cases)
- Supporting check: forecast-weighted mean excess next-bar return: 0.0022097, passed: True
- Counts: cases (bars with a forecast above 0): 1187, days: 576
- Decided by: The slope's t is between -2 and 2.
- Reading: Situation check: an active bar agrees when it is long (forecast > 0) and the component's raw value (the day's scaled return) is below 0, using the day's close-to-close return where the raw value is missing; the slope is an OLS of the excess return on the forecast with an intercept, its t from standard errors clustered by UTC day (scores summed per day, G/(G-1) correction); cases are bars with forecast > 0 and a next close in the same window.
- Size: unusual move +0.02 % (t 0.09, the cases of one day together: 419 days) per case over 1 bars, 0.004 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.12 %; 781 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.117 (not below 1), 1187 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/034-01.b2_falling-agitated-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/034-01.b2_falling-agitated-fall-rebound_1d`
Measure: `measure.py`
