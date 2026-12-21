---
plan: 133-01.c1.g1.b1.b1_heavy-breakout-continuation-wider_4h
idea: 133-01.c1.g1.b1.b1_heavy-breakout-continuation-wider
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 3-bar return of long bets over the coin's normal 3-bar drift: 0.00365867; t of the mean, deviations summed per day: 3.59371 (threshold: confirm: positive with t >= 2 and supporting check passing; reject: negative with t <= -2)
- Supporting check: mean excess, forecast above median minus below median: None, passed: False
- Counts: distinct days with cases: 2220, cases: 6638
- Decided by: t >= 2 but the supporting check fails.
- Reading: A case is the first long bet (forecast rise >= 2 points from its lowest long level since the last bet) in each 3-bar grid cell from the window's first row, its return taken from that bet bar's close; drift is the mean of the coin's non-overlapping 3-bar grid returns over all its windows; the day-clustered t uses a G/(G-1) factor so that one case per day gives the ordinary t; cases at the median forecast are left out of the supporting check; and the plan's 100-day minimum is applied as 'not observable'.
- Size: unusual move +0.37 % (t 3.59, the cases of one day together: 2220 days) per case over 3 bars, 0.090 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.45 %; 6638 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.594 (not below 1), 2220 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g1.b1.b1_heavy-breakout-continuation-wider_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1.g1.b1.b1_heavy-breakout-continuation-wider_4h`
Measure: `measure.py`
