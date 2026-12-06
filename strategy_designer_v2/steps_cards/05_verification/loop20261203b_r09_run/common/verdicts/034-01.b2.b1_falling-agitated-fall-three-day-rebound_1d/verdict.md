---
plan: 034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d
idea: 034-01.b2.b1_falling-agitated-fall-three-day-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2609 of 2609; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-bar forward return minus coin mean 3-bar return on forecast: 0.00133145; slope t, clustered by day: 1.94528 (threshold: slope t >= 2 (with supporting check) confirms; t <= -2 rejects; at least 30 cases)
- Supporting check: forecast-weighted mean of 3-bar return minus coin mean 3-bar return > 0: 0.0125659, passed: True
- Counts: cases: 786, days: 245, active bars: 2609
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Each case is a falling-and-agitated grid bar (positions 0, 3, 6, ... of each window) with a positive forecast and a full 3-bar forward return inside its window. The coin's mean is taken over all its full 3-bar grid returns in all windows. The slope is a one-variable least-squares fit with an intercept. 'Cases on the same day summed as one piece of evidence' is read as a day-clustered standard error, with the G/(G-1) correction.
- Size: unusual move +0.46 % (t 0.97, the cases of one day together: 485 days) per case over 3 bars, 0.054 of the coin's usual move (8.81 %); normal drift in its direction +0.31 %, total +0.77 %; 1330 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.945 (not below 1), 786 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r09_run/plans/034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r09_run/common/backtests/034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d`
Measure: `measure.py`
