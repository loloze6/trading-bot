---
plan: 058-03.b1.d2.e1_calm-rise-signed-average-distance_1d
idea: 058-03.b1.d2.e1_calm-rise-signed-average-distance
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3954 of 3954; 90 % needed).
Evidence:
- Main measure: OLS slope of 15-bar excess return on ma_dist forecast: 0.00260994; OLS slope t: 2.12267 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; over at least 100 rising calm grid cases)
- Supporting check: none
- Counts: rising calm grid cases: 255, active bars: 3954
- Decided by: The slope of the 15-bar excess return on the forecast is positive with t >= 2 over at least 100 grid cases.
- Reading: Grid bars are positions 0, 15, 30, ... of each window with a full 15-bar forward return inside the window, the coin's drift is the mean of those grid returns over all its windows and all regimes, the slope's t is the ordinary OLS t (scipy linregress), and the plan's 'fewer than 100 cases' is reported as not observable per the minimum-count rule.
- Size: unusual move +0.49 % (t 0.39, the cases of one day together: 203 days) per case over 15 bars, 0.035 of the coin's usual move (18.49 %); normal drift in its direction +0.53 %, total +1.02 %; 308 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/058-03.b1.d2.e1_calm-rise-signed-average-distance_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/common/backtests/058-03.b1.d2.e1_calm-rise-signed-average-distance_1d`
Measure: `measure.py`
