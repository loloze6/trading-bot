---
plan: 038-01_rising-market-scaled-rally-continuation_1d
idea: 038-01_rising-market-scaled-rally-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (7900 of 7900; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 3-bar forward return on forecast (rising-regime grid bars): 0.000855281; OLS slope t: 4.14858 (threshold: confirm: slope > 0 with t >= 2 (and mean strength > 0); reject: slope < 0 with t <= -2)
- Supporting check: mean strength (unusual move / usual 3-bar move) of long cases: 0.023329, passed: True
- Counts: grid cases with forecast > 0 (pooled): 2555, grid cases in rising regime (all, incl. forecast 0): 4961, supporting cases (bets): 2715
- Decided by: The slope is positive with t >= 2 and the mean unusual move (strength) of the cases is above 0.
- Reading: The rising profile is read as regime_trend == 'rising' on the grid bar, the excess is the forward return minus the coin's mean non-overlapping 3-bar grid return over all windows, the slope's t is the OLS t with intercept, the supporting cases are the workflow's bets (forecast rise >= 2, first per 3-bar grid cell) on all bars without a regime filter, and the plan's minimum of 100 grid cases with forecast > 0 counts rising-regime grid bars with forecast > 0 and yields 'not observable' when unmet.
- Size: unusual move +0.17 % (t 0.59, the cases of one day together: 1161 days) per case over 3 bars, 0.023 of the coin's usual move (8.81 %); normal drift in its direction +0.44 %, total +0.61 %; 2715 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/replay_night7_panic_run/plans/038-01_rising-market-scaled-rally-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night7_panic_run/common/backtests/038-01_rising-market-scaled-rally-continuation_1d`
Measure: `measure.py`
