---
plan: 063-01.d2.e1.e1.e1.e2.e1_calm-rise-exceptional-burst-continues_1d
idea: 063-01.d2.e1.e1.e1.e2.e1_calm-rise-exceptional-burst-continues
fit: exact
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (729 of 729; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 10-bar return (cases with forecast > 0): None (threshold: confirm: > 0 with t >= 2 and slope > 0; reject: < 0 with t <= -2)
- Supporting check: OLS slope of excess return on forecast: None, passed: None
- Counts: cases with forecast > 0: 66, days: 39
- Decided by: Only 66 cases with forecast > 0, below the plan's minimum of 100.
- Reading: Grid cases are bars at positions 0,10,20,... of each window with a full 10-bar return inside the window; the coin's mean is the mean of all its grid 10-bar returns over all windows; days are UTC dates.
- Size: unusual move +3.12 % (t 1.75, the cases of one day together: 126 days) per case over 10 bars, 0.156 of the coin's usual move (14.09 %); normal drift in its direction +1.62 %, total +4.74 %; 166 cases
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e2.e1_calm-rise-exceptional-burst-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e2.e1_calm-rise-exceptional-burst-continues_1d`
Measure: `measure.py`
