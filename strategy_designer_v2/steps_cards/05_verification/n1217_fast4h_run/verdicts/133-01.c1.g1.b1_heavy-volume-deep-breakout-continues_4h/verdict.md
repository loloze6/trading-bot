---
plan: 133-01.c1.g1.b1_heavy-volume-deep-breakout-continues_4h
idea: 133-01.c1.g1.b1_heavy-volume-deep-breakout-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 3-bar excess return of long bets over the coin's normal 3-bar drift: 0.00365867; t of the mean, cases grouped by day: 3.59452 (threshold: confirm: mean > 0 with day-grouped t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2)
- Supporting check: mean excess of cases above median forecast minus below median: None, passed: None
- Counts: cases: 6638, distinct days: 2220
- Decided by: A confirming t, but the supporting check is at or below 0 (or not computable), so inconclusive.
- Reading: A case is the first long bet (forecast rise >= 2 points from its lowest long level since the last bet) in each non-overlapping 3-bar grid cell, returned from its own close; drift is the coin's mean 3-bar return on that grid over all windows; t groups cases by UTC date with day-summed deviations and no small-sample factor; the median split uses strictly above/below; the plan's minimums (100 cases, 60 days) give 'not observable'.
- Size: unusual move +0.37 % (t 3.59, the cases of one day together: 2220 days) per case over 3 bars, 0.090 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.45 %; 6638 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.595 (not below 1), 6638 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g1.b1_heavy-volume-deep-breakout-continues_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1.g1.b1_heavy-volume-deep-breakout-continues_4h`
Measure: `measure.py`
