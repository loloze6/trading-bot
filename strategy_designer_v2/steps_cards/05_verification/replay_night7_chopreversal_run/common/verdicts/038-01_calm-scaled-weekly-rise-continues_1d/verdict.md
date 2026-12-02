---
plan: 038-01_calm-scaled-weekly-rise-continues_1d
idea: 038-01_calm-scaled-weekly-rise-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (8519 of 8519; 90 % needed).
Evidence:
- Main measure: t of the slope of the 5-day unusual return on the forecast: 1.33289; OLS slope t: 1.33289 (threshold: confirm if t >= 2 (with mean unusual move > 0); reject if t <= -2; otherwise inconclusive)
- Supporting check: mean unusual 5-day move over the cases > 0: 0.000148548, passed: True
- Counts: grid cases with forecast > 0: 1665
- Decided by: The slope's t is between -2 and 2, which the plan calls inconclusive.
- Reading: The sample is every bar at positions 0, 5, 10, ... of each window with forecast > 0 and a 5-bar forward close inside the window (no extra filter on the regime columns, as the plan writes it); the drift is the coin's mean 5-day return on the same grid over all its windows; the regression is one pooled OLS across all coins, and the slope's t is slope / its standard error.
- Size: unusual move +0.14 % (t 0.32, the cases of one day together: 774 days) per case over 5 bars, 0.005 of the coin's usual move (11.28 %); normal drift in its direction +0.54 %, total +0.68 %; 1977 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.333 (not below 1), 1665 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_chopreversal_run/plans/038-01_calm-scaled-weekly-rise-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night7_chopreversal_run/common/backtests/038-01_calm-scaled-weekly-rise-continues_1d`
Measure: `measure.py`
