---
plan: 107-02.e2.e1_steady-up-closes-twenty-days_1d
idea: 107-02.e2.e1_steady-up-closes-twenty-days
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1795 of 1795; 90 % needed).
Evidence:
- Main measure: slope of 20-bar excess forward return on 10-day up-close share (rising-calm grid cases, date-clustered SE): 0.12545; slope t, standard errors clustered by date: 1.0243 (threshold: confirm if slope t >= 2 (with positive supporting mean); reject if slope t <= -2)
- Supporting check: mean excess 20-bar forward return on grid bars with forecast above 0: 0.0640727, passed: True
- Counts: grid cases in the regime: 148, distinct dates: 66, supporting grid bars with forecast above 0: 73
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation = share above one half on the long side (regime left to code); cases are rising/calm grid bars (positions 0, 20, ... of each window) with a 20-bar forward return inside the window; the share is the recorded raw value + 0.5, recomputed from prices where not recorded (up close read as close above previous close, the reading that matches the recorded values better); the excess removes the coin's mean non-overlapping 20-bar return over all its windows; the supporting check uses all grid bars with forecast above 0; the plan's minimum counts are treated as 'not observable' per the workflow.
- Size: unusual move +2.82 % (t 0.83, the cases of one day together: 116 days) per case over 20 bars, 0.077 of the coin's usual move (26.01 %); normal drift in its direction +3.63 %, total +6.45 %; 158 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.024 (not below 1), 148 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-02.e2.e1_steady-up-closes-twenty-days_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-02.e2.e1_steady-up-closes-twenty-days_1d`
Measure: `measure.py`
