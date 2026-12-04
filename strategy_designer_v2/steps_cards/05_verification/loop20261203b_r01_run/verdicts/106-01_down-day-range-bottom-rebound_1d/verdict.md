---
plan: 106-01_down-day-range-bottom-rebound_1d
idea: 106-01_down-day-range-bottom-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (703 of 703; 90 % needed).
Evidence:
- Main measure: slope of excess 3-bar forward return on forecast (forecast > 0, non-overlapping grid): 0.00140726; slope t (day-clustered): 1.0004 (threshold: slope t >= +2 with mean excess > 0 confirms; slope t <= -2 rejects; at least 100 cases)
- Supporting check: mean excess 3-bar return over the cases: 0.0053586, passed: True
- Counts: cases on the grid across all coins and windows: 215, days: 151
- Decided by: The slope's t lies between -2 and +2, which the plan calls inconclusive.
- Reading: Active bars are those with forecast != 0 whose down day and 20-day range position can be read (first row of a window excluded); the lower half is read from the recorded raw Donchian position (midpoint 0 if centred, 0.5 if on 0..1), else from the window's own 20-bar high/low; the slope's t uses day-clustered standard errors (each day's score contributions summed); the holding drift is the coin's mean 3-bar return on the non-overlapping grid of all its windows.
- Size: unusual move +0.21 % (t 0.38, the cases of one day together: 275 days) per case over 3 bars, 0.032 of the coin's usual move (8.52 %); normal drift in its direction +0.50 %, total +0.72 %; 378 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.000 (not below 1), 215 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/106-01_down-day-range-bottom-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/106-01_down-day-range-bottom-rebound_1d`
Measure: `measure.py`
