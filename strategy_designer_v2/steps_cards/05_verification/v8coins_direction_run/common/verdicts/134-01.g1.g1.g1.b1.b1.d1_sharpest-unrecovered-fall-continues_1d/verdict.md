---
plan: 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d
idea: 134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues
fit: adapted
status: confirmed
---
Situation check: 98 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (371 of 371; 90 % needed).
Evidence:
- Main measure: mean short-direction unusual 10-bar move: 0.0378125; t of the mean, cases summed per day: 2.93977 (threshold: confirm: mean > 0 with day-clustered t >= 2 from >= 30 cases and slope > 0; reject: mean t <= -2 or slope t <= -2)
- Supporting check: slope of unusual move on abs(forecast): 0.00126426, passed: True
- Counts: cases: 266, days: 100, active bars: 371, slope t: 0.466043
- Decided by: The mean short-direction unusual move is above 0 with t >= 2 from at least 30 cases, and the slope on forecast size is positive.
- Reading: Cases are short bets (a rise of the short forecast of at least 2 points from its lowest level since the last bet, from 0 after a flat or side change), the first in each cell of each window's 10-bar grid, kept only when the 10-bar return stays inside the window; drift is each coin's mean non-overlapping 10-bar return over all its windows; the mean's t sums deviations per day (with G/(G-1) correction) and the slope's t is ordinary OLS; fewer than 30 cases is reported as not observable; the situation check uses the recorded fall_depth raw value and the 3-bar return from closes, bars lacking 3 prior bars counting as not in the situation.
- Size: unusual move +3.78 % (t 2.95, the cases of one day together: 100 days) per case over 10 bars, 0.246 of the coin's usual move (16.68 %); normal drift in its direction -0.70 %, total +3.08 %; 266 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/common/backtests/134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues_1d`
Measure: `measure.py`
