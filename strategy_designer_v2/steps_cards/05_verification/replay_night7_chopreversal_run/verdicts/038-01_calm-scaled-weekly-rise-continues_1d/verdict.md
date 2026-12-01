---
plan: 038-01_calm-scaled-weekly-rise-continues_1d
idea: 038-01_calm-scaled-weekly-rise-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (4057 of 4057; 90 % needed).
Evidence:
- Main measure: t of the slope of the 5-day unusual return on the forecast: 2.48097; OLS slope t: 2.48097 (threshold: confirm if t >= 2 (with mean unusual move > 0); reject if t <= -2; otherwise inconclusive)
- Supporting check: mean unusual 5-day move over the cases > 0: -0.000555985, passed: False
- Counts: grid cases with forecast > 0: 786
- Decided by: The slope's t is >= 2 but the mean unusual 5-day move is <= 0, which the plan calls inconclusive.
- Reading: The sample is every bar at positions 0, 5, 10, ... of each window with forecast > 0 and a 5-bar forward close inside the window (no extra filter on the regime columns, as the plan writes it); the drift is the coin's mean 5-day return on the same grid over all its windows; the regression is one pooled OLS across all coins, and the slope's t is slope / its standard error.
- Size: unusual move -0.14 % (t -0.31, the cases of one day together: 521 days) per case over 5 bars, -0.020 of the coin's usual move (10.60 %); normal drift in its direction +0.66 %, total +0.52 %; 929 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.481 (not below 1), 786 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_chopreversal_run/plans/038-01_calm-scaled-weekly-rise-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night7_chopreversal_run/backtests/038-01_calm-scaled-weekly-rise-continues_1d`
Measure: `measure.py`
