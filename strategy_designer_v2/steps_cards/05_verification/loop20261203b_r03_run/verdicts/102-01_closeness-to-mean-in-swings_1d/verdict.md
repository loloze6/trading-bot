---
plan: 102-01_closeness-to-mean-in-swings_1d
idea: 102-01_closeness-to-mean-in-swings
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2844 of 2844; 90 % needed).
Evidence:
- Main measure: slope t of 5-bar excess return on forecast (deviations summed per day): 2.86925e-05; slope t, day-clustered: 0.0194475 (threshold: confirm if t >= 2 (with top-minus-bottom third > 0); reject if t <= -2)
- Supporting check: mean excess 5-bar return, top third minus bottom third of forecasts: 0.00108002, passed: True
- Counts: independent 5-bar cases (days) in the regime: 213, cases (coin-bars): 559
- Decided by: The slope's t is between -2 and 2, which is inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.019 (below 1), 213 cases (30 needed).
- Reading: The situation is read as the bars where the proximity component's raw value is recorded and lies in (0, 1] (a close at or below the mean counts as gap 0), with a long forecast; cases are grid bars with forecast > 0 and a 5-bar return inside the window, holding is the coin's mean over all its windows' grid bars, the slope's t uses an OLS with intercept and day-clustered (CR1) errors, and thirds are the n//3 lowest and highest forecasts by stable sort.
- Size: unusual move +0.00 % (t 0.00, the cases of one day together: 160 days) per case over 5 bars, 0.031 of the coin's usual move (11.22 %); normal drift in its direction +0.58 %, total +0.58 %; 223 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.019 (below 1), 213 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/102-01_closeness-to-mean-in-swings_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/102-01_closeness-to-mean-in-swings_1d`
Measure: `measure.py`
