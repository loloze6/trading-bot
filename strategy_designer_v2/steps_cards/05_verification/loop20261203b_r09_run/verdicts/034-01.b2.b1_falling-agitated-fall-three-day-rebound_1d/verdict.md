---
plan: 034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d
idea: 034-01.b2.b1_falling-agitated-fall-three-day-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1192 of 1192; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-bar forward return minus coin mean 3-bar return on forecast: 0.00166875; slope t, clustered by day: 2.55562 (threshold: slope t >= 2 (with supporting check) confirms; t <= -2 rejects; at least 30 cases)
- Supporting check: forecast-weighted mean of 3-bar return minus coin mean 3-bar return > 0: 0.0100485, passed: True
- Counts: cases: 356, days: 192, active bars: 1192
- Decided by: The slope's t is 2 or more, the forecast-weighted mean excess return is above 0, with at least 30 cases.
- Reading: Each case is a falling-and-agitated grid bar (positions 0, 3, 6, ... of each window) with a positive forecast and a full 3-bar forward return inside its window. The coin's mean is taken over all its full 3-bar grid returns in all windows. The slope is a one-variable least-squares fit with an intercept. 'Cases on the same day summed as one piece of evidence' is read as a day-clustered standard error, with the G/(G-1) correction.
- Size: unusual move +0.47 % (t 1.09, the cases of one day together: 351 days) per case over 3 bars, 0.062 of the coin's usual move (8.19 %); normal drift in its direction +0.25 %, total +0.72 %; 609 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.001049 on the check half (2022 onward) against +0.001669 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r09_run/plans/034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d`
Measure: `measure.py`
