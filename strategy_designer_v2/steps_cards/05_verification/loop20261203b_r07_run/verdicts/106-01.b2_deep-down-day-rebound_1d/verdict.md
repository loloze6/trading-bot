---
plan: 106-01.b2_deep-down-day-rebound_1d
idea: 106-01.b2_deep-down-day-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (970 of 970; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 3-bar return on forecast: 0.00165006; OLS t of slope: 2.11986 (threshold: confirm: slope > 0 with t >= 2 and weighted mean excess > 0; reject: slope < 0 with t <= -2; at least 100 cases)
- Supporting check: forecast-weighted mean excess 3-bar return: 0.0109796, passed: True
- Counts: cases: 296
- Decided by: The slope is positive with t >= 2 and the forecast-weighted mean excess return is above 0.
- Reading: Cases are pooled over all coins and windows on each window's 3-bar grid from its first row, dropping grid bars without a full 3-bar forward return in the window; the coin's mean 3-bar return is taken over all its grid bars of all windows; the slope's t is the ordinary OLS t; 'fewer than 100 cases' is treated as the plan's minimum count, hence 'not observable'.
- Size: unusual move +0.25 % (t 0.54, the cases of one day together: 372 days) per case over 3 bars, 0.030 of the coin's usual move (8.56 %); normal drift in its direction +0.55 %, total +0.81 %; 511 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0009275 on the check half (2022 onward) against +0.00165 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/106-01.b2_deep-down-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2_deep-down-day-rebound_1d`
Measure: `measure.py`
