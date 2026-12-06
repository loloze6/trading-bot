---
plan: 058-03.b1.d2.e1_calm-rise-signed-average-distance_1d
idea: 058-03.b1.d2.e1_calm-rise-signed-average-distance
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3006 of 3006; 90 % needed).
Evidence:
- Main measure: OLS slope of 15-bar excess return on ma_dist forecast: 0.00359851; OLS slope t: 2.48761 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; over at least 100 rising calm grid cases)
- Supporting check: none
- Counts: rising calm grid cases: 195, active bars: 3006
- Decided by: The slope of the 15-bar excess return on the forecast is positive with t >= 2 over at least 100 grid cases.
- Reading: Grid bars are positions 0, 15, 30, ... of each window with a full 15-bar forward return inside the window, the coin's drift is the mean of those grid returns over all its windows and all regimes, the slope's t is the ordinary OLS t (scipy linregress), and the plan's 'fewer than 100 cases' is reported as not observable per the minimum-count rule.
- Size: unusual move +1.06 % (t 0.85, the cases of one day together: 171 days) per case over 15 bars, 0.059 of the coin's usual move (17.86 %); normal drift in its direction +0.59 %, total +1.65 %; 229 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0007414 on the check half (2022 onward) against +0.003599 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/058-03.b1.d2.e1_calm-rise-signed-average-distance_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/058-03.b1.d2.e1_calm-rise-signed-average-distance_1d`
Measure: `measure.py`
