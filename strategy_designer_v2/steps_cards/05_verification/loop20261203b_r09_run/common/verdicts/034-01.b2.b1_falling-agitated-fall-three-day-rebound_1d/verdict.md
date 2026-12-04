---
plan: 034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d
idea: 034-01.b2.b1_falling-agitated-fall-three-day-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2109 of 2109; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-bar forward return minus coin mean 3-bar return on forecast: 0.00123081; slope t, clustered by day: 2.03935 (threshold: slope t >= 2 (with supporting check) confirms; t <= -2 rejects; at least 30 cases)
- Supporting check: forecast-weighted mean of 3-bar return minus coin mean 3-bar return > 0: 0.011624, passed: True
- Counts: cases: 634, days: 233, active bars: 2109
- Decided by: The slope's t is 2 or more, the forecast-weighted mean excess return is above 0, with at least 30 cases.
- Reading: Each case is a falling-and-agitated grid bar (positions 0, 3, 6, ... of each window) with a positive forecast and a full 3-bar forward return inside its window. The coin's mean is taken over all its full 3-bar grid returns in all windows. The slope is a one-variable least-squares fit with an intercept. 'Cases on the same day summed as one piece of evidence' is read as a day-clustered standard error, with the G/(G-1) correction.
- Size: unusual move +0.41 % (t 0.95, the cases of one day together: 446 days) per case over 3 bars, 0.051 of the coin's usual move (8.33 %); normal drift in its direction +0.26 %, total +0.67 %; 1064 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261203b_r09_run/plans/034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r09_run/common/backtests/034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d`
Measure: `measure.py`
