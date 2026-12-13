---
plan: 126-02.e3_single-heavy-up-day-continues_1d
idea: 126-02.e3_single-heavy-up-day-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (169 of 169; 90 % needed).
Evidence:
- Main measure: mean unusual 5-day move per case (return minus coin's mean 5-bar return), before costs: 0.0279433; t of the mean, cases summed per day: 1.7987 (threshold: mean > 0 with t >= 2 confirms (with supporting check); mean < 0 with t <= -2 rejects; at least 30 case-days)
- Supporting check: cases' mean excess 5-day return minus ordinary up days': 0.0286133, passed: True
- Counts: case-days: 107, cases: 117, ordinary up-day cells: 448, active bars: 168
- Decided by: The t of the mean unusual move lies between -2 and 2.
- Reading: Situation check on active bars whose 1-day return and 30-day volume ratio can be evaluated (recorded 'burst' raw value, else recomputed from prices; bars without enough in-window history left out); cases are forecast rises of at least 2 points from the lowest long level since the last bet (reset at 0), kept only on rising calm bars per the plan's regime, first case per 5-bar grid cell, return from the signal bar's close; ordinary up days are likewise the first qualifying bar per grid cell; the plan's 'fewer than 30 case-days' is treated as the minimum count (not observable).
- Size: unusual move +2.79 % (t 1.81, the cases of one day together: 107 days) per case over 5 bars, 0.211 of the coin's usual move (11.73 %); normal drift in its direction +0.76 %, total +3.55 %; 117 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.799 (not below 1), 107 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/126-02.e3_single-heavy-up-day-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/126-02.e3_single-heavy-up-day-continues_1d`
Measure: `measure.py`
