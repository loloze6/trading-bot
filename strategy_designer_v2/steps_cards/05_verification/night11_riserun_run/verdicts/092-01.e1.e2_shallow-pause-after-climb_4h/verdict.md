---
plan: 092-01.e1.e2_shallow-pause-after-climb_4h
idea: 092-01.e1.e2_shallow-pause-after-climb
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 18-bar move per case (return from signal close minus coin's normal 18-bar drift): 0.00298562; t of the mean, clustered by day: 1.05862 (threshold: confirm: mean > 0 with day-clustered t >= 2 and supporting difference > 0; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move, upper half minus lower half of entry forecast (split at median): -0.00086536, passed: False
- Counts: cases: 1228, distinct days: 701
- Decided by: The t of the mean unusual move lies between -2 and 2, which the plan calls inconclusive.
- Reading: Cases are long bets (forecast rise of >= 2 from its lowest level since the last bet, from 0 after a flat), the first bet of each 18-bar grid cell per coin and window; the situation is checked as a down close after >= 2 up closes (counted inside the window) with a positive forecast, the rising-calm profile being added by code; the upper half is entry forecast above the median and the lower half at or below it; 'fewer than 30 cases on fewer than 30 distinct days' is read as both minimums (30 cases and 30 days) being required; the clustered t uses per-day summed deviations with a G/(G-1) correction.
- Size: unusual move +0.30 % (t 1.06, the cases of one day together: 701 days) per case over 18 bars, 0.031 of the coin's usual move (8.07 %); normal drift in its direction +0.52 %, total +0.82 %; 1228 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.059 (not below 1), 1228 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e2_shallow-pause-after-climb_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/092-01.e1.e2_shallow-pause-after-climb_4h`
Measure: `measure.py`
