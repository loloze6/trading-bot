---
plan: 077-01_choppy-calm-swing-rise-carries_1d
idea: 077-01_choppy-calm-swing-rise-carries
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1157 of 1157; 90 % needed).
Evidence:
- Main measure: mean unusual 7-bar move after forecast rises of >= 2 points (one per 7-bar grid cell): 0.0171618; t of the mean, cases grouped by day: 1.38402 (threshold: confirm: mean > 0 with t >= 2 and supporting check passing; reject: mean < 0 with t <= -2; at least 30 case-days)
- Supporting check: mean unusual move above median forecast minus below median: 0.0286088, passed: True
- Counts: case-days: 160, cases: 225
- Decided by: The t of the mean unusual move lies between -2 and 2.
- Reading: A case is a rise of the long forecast of at least 2 points from its lowest level since its last bet (from 0 at each window's start and after a flat bar), the first such bar in each 7-bar grid cell counted from each window's first row; cases without 7 bars ahead in their window are dropped; the drift is the coin's mean of non-overlapping 7-bar returns over all its windows; t is the mean over a day-clustered standard error (deviations summed per UTC day, G/(G-1) correction); the supporting check splits cases strictly above and below the median signal-bar forecast; the plan's 'fewer than 30 case-days' is reported as not observable; the raw vsr is the recorded carry last_history_value, recomputed from closes where not recorded.
- Size: unusual move +1.72 % (t 1.39, the cases of one day together: 160 days) per case over 7 bars, 0.140 of the coin's usual move (12.91 %); normal drift in its direction +0.68 %, total +2.39 %; 225 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.384 (not below 1), 160 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_chopstretch_run/plans/077-01_choppy-calm-swing-rise-carries_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/common/backtests/077-01_choppy-calm-swing-rise-carries_1d`
Measure: `measure.py`
