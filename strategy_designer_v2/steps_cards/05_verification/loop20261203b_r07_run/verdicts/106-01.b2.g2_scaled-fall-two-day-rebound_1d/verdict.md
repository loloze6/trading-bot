---
plan: 106-01.b2.g2_scaled-fall-two-day-rebound_1d
idea: 106-01.b2.g2_scaled-fall-two-day-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (970 of 970; 90 % needed).
Evidence:
- Main measure: slope of excess 2-bar return on forecast (cases in choppy agitated, non-overlapping grid): 0.00127331; OLS slope t: 2.38528 (threshold: confirm: slope t >= 2 and forecast-weighted mean excess > 0; reject: slope t <= -2)
- Supporting check: forecast-weighted mean excess 2-bar return > 0: 0.00766738, passed: True
- Counts: cases: 468
- Decided by: The slope's t is 2 or more and the forecast-weighted mean excess return is above 0 (confirm rule).
- Reading: The plan's 'fewer than 30 cases' is applied as its minimum count (status not observable); cases are grid bars (positions 0, 2, 4, ... of each window) with forecast > 0, regime_trend 'choppy' and regime_agitation 'agitated', and a close 2 bars later in the same window; the coin's mean 2-bar return is taken over every grid bar of all its windows; the slope's t is the OLS slope over its standard error.
- Size: unusual move +0.62 % (t 1.76, the cases of one day together: 419 days) per case over 2 bars, 0.089 of the coin's usual move (6.86 %); normal drift in its direction +0.36 %, total +0.98 %; 582 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0008456 on the check half (2022 onward) against +0.001273 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/106-01.b2.g2_scaled-fall-two-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.g2_scaled-fall-two-day-rebound_1d`
Measure: `measure.py`
