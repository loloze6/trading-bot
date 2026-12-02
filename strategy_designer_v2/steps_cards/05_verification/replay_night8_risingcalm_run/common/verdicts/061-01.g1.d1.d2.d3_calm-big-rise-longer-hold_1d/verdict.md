---
plan: 061-01.g1.d1.d2.d3_calm-big-rise-longer-hold_1d
idea: 061-01.g1.d1.d2.d3_calm-big-rise-longer-hold
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2193 of 2193; 90 % needed).
Evidence:
- Main measure: mean 10-bar unusual move (return minus coin's normal 10-bar drift) after long bets: 0.00460077; t of the mean, cases of one day taken together: 0.442183 (threshold: confirm: mean > 0 with day-clustered t >= 2 and supporting check passing; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move above median forecast minus below median: 0.0158557, passed: True
- Counts: distinct case days: 311, cases: 516
- Decided by: The t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.442 (below 1), 311 cases (30 needed).
- Reading: A case is the first long bet (forecast rise of >= 2 points from its lowest level since the last bet, from 0 after a flat) in each 10-bar grid cell from each window's first row, cases without 10 bars left in the window are dropped, the normal drift is the mean of each coin's non-overlapping 10-bar returns over all its windows, the day-clustered t uses a G/(G-1) correction, and cases exactly at the median forecast are in neither half of the supporting check.
- Size: unusual move +0.46 % (t 0.44, the cases of one day together: 311 days) per case over 10 bars, 0.023 of the coin's usual move (14.98 %); normal drift in its direction +0.96 %, total +1.42 %; 516 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.442 (below 1), 311 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_risingcalm_run/plans/061-01.g1.d1.d2.d3_calm-big-rise-longer-hold_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingcalm_run/common/backtests/061-01.g1.d1.d2.d3_calm-big-rise-longer-hold_1d`
Measure: `measure.py`
