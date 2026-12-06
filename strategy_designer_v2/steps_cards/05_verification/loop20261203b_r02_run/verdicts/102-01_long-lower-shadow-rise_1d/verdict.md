---
plan: 102-01_long-lower-shadow-rise_1d
idea: 102-01_long-lower-shadow-rise
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (475 of 475; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar return of the cases (return minus coin's normal 3-bar drift): 0.000616822; t of the mean, cases on the same day summed: 0.118661 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: least-squares slope of excess 3-bar return on signal-bar forecast: 0.00545936, passed: True
- Counts: cases: 353, distinct days: 241
- Decided by: The t of the mean excess 3-bar return lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.119 (below 1), 353 cases (30 needed).
- Reading: Cases are the long-side bets (forecast rising >= 2 points from its lowest level since the last bet, from 0 after a flat), the first per 3-bar grid cell counted from each window's first row, dropped when the window lacks 3 later bars; the drift is the coin's mean non-overlapping 3-bar return over all its windows; the day-clustered t uses a D/(D-1) correction; an unmet minimum count gives 'not observable' as the workflow requires.
- Size: unusual move +0.06 % (t 0.12, the cases of one day together: 241 days) per case over 3 bars, 0.006 of the coin's usual move (8.36 %); normal drift in its direction +0.35 %, total +0.41 %; 353 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.119 (below 1), 353 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/102-01_long-lower-shadow-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/102-01_long-lower-shadow-rise_1d`
Measure: `measure.py`
