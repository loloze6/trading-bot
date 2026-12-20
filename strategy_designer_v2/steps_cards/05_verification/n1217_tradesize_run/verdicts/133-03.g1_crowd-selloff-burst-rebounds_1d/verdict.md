---
plan: 133-03.g1_crowd-selloff-burst-rebounds_1d
idea: 133-03.g1_crowd-selloff-burst-rebounds
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 2-bar return after a forecast rise of at least 2 points (long): 0.0092731; t of the mean, cases of one day summed: 3.16333 (threshold: confirm: mean > 0 with t >= 2 and slope check passed; reject: mean < 0 with t <= -2)
- Supporting check: slope of unusual 2-bar return on forecast at signal bar, t >= 2 (day-clustered): -0.0326063, passed: False
- Counts: cases: 1685, distinct days: 924
- Decided by: The mean unusual 2-bar return is positive with t >= 2 but the slope check fails.
- Reading: Cases are the first long bet (forecast rise >= 2 from its lowest level since the last bet, from 0 after flat) in each 2-bar grid cell of a window with its 2-bar return inside the window, drift is the coin's mean non-overlapping 2-bar return over all its windows, t's use day-clustered standard errors with a D/(D-1) correction, and the plan's minimum of 100 cases on 60 days yields 'not observable' when unmet.
- Size: unusual move +0.93 % (t 3.17, the cases of one day together: 924 days) per case over 2 bars, 0.113 of the coin's usual move (7.74 %); normal drift in its direction +0.23 %, total +1.16 %; 1685 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.163 (not below 1), 1685 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-03.g1_crowd-selloff-burst-rebounds_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-03.g1_crowd-selloff-burst-rebounds_1d`
Measure: `measure.py`
