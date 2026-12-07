---
plan: 107-03.e1.e1.e1_swing-scaled-climb-above-own-range_1d
idea: 107-03.e1.e1.e1_swing-scaled-climb-above-own-range
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1998 of 1998; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess return on forecast (rising calm, non-overlapping grid): 0.00421079; OLS slope t: 3.50123 (threshold: confirm: slope t >= 2 with supporting check passing; reject: slope t <= -2)
- Supporting check: mean excess 10-bar return on grid bars with forecast > 0: 0.0176914, passed: True
- Counts: grid bars with forecast > 0: 189, grid bars in rising calm regime: 482
- Decided by: The slope's t is 2 or more and the mean excess return on forecast > 0 grid bars is above 0.
- Reading: The grid is positions 0, 10, 20, ... of each window, and only grid bars with a full 10-bar forward return inside the window count. The coin's mean 10-bar return is taken over all its grid bars in all windows, whatever their regime. Slope and t come from one pooled OLS over all coins, using the rising calm grid bars and including those with forecast 0. Fewer than 30 forecast > 0 grid bars is reported as not observable, per the workflow's minimum-count rule.
- Size: unusual move +2.54 % (t 1.90, the cases of one day together: 213 days) per case over 10 bars, 0.157 of the coin's usual move (16.68 %); normal drift in its direction +1.53 %, total +4.06 %; 286 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-03.e1.e1.e1_swing-scaled-climb-above-own-range_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/common/backtests/107-03.e1.e1.e1_swing-scaled-climb-above-own-range_1d`
Measure: `measure.py`
