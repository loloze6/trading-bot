---
plan: 022-03_combined-extremes-larger-moves.g1_large-up-days-keep-rising_1d
idea: 022-03_combined-extremes-larger-moves.g1_large-up-days-keep-rising
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope t of 5-bar excess return on forecast, positive-forecast grid bars: 0.00178456; OLS slope t: 6.01687 (threshold: confirm if t >= 2 with positive forecast-weighted mean excess; reject if t <= -2)
- Supporting check: forecast-weighted mean 5-bar excess return > 0: 0.00940812, passed: True
- Counts: positive-forecast grid cases: 5291
- Decided by: The slope's t is 2 or more and the forecast-weighted mean excess return is positive.
- Reading: The normal drift is each coin's mean non-overlapping 5-bar grid return over all its windows, the regression pools all coins' positive-forecast grid cases into one OLS, and a grid bar whose 5-bar return would end beyond its window is dropped.
- Size: unusual move -0.14 % (t -0.46, the cases of one day together: 1968 days) per case over 5 bars, -0.012 of the coin's usual move (12.26 %); normal drift in its direction +0.73 %, total +0.59 %; 9995 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night3_learned_run/plans/022-03_combined-extremes-larger-moves.g1_large-up-days-keep-rising_1d.md`
Record: `steps_cards/04_backtest/night3_learned_run/common/backtests/022-03_combined-extremes-larger-moves.g1_large-up-days-keep-rising_1d`
Measure: `measure.py`
