---
plan: 077-01_choppy-calm-swing-rise-carries_1d
idea: 077-01_choppy-calm-swing-rise-carries
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (515 of 515; 90 % needed).
Evidence:
- Main measure: mean unusual 7-bar move after forecast rises of >= 2 points (one per 7-bar grid cell): 0.0034905; t of the mean, cases grouped by day: 0.237006 (threshold: confirm: mean > 0 with t >= 2 and supporting check passing; reject: mean < 0 with t <= -2; at least 30 case-days)
- Supporting check: mean unusual move above median forecast minus below median: -0.0141557, passed: False
- Counts: case-days: 82, cases: 96
- Decided by: The t of the mean unusual move lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.237 (below 1), 82 cases (30 needed).
- Reading: A case is a rise of the long forecast of at least 2 points from its lowest level since its last bet (from 0 at each window's start and after a flat bar), the first such bar in each 7-bar grid cell counted from each window's first row; cases without 7 bars ahead in their window are dropped; the drift is the coin's mean of non-overlapping 7-bar returns over all its windows; t is the mean over a day-clustered standard error (deviations summed per UTC day, G/(G-1) correction); the supporting check splits cases strictly above and below the median signal-bar forecast; the plan's 'fewer than 30 case-days' is reported as not observable; the raw vsr is the recorded carry last_history_value, recomputed from closes where not recorded.
- Size: unusual move +0.35 % (t 0.24, the cases of one day together: 82 days) per case over 7 bars, 0.034 of the coin's usual move (12.44 %); normal drift in its direction +1.00 %, total +1.35 %; 96 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.237 (below 1), 82 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_chopstretch_run/plans/077-01_choppy-calm-swing-rise-carries_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/backtests/077-01_choppy-calm-swing-rise-carries_1d`
Measure: `measure.py`
