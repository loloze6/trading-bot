---
plan: 133-01.e1_up-day-volume-intensity-tilt_1d
idea: 133-01.e1_up-day-volume-intensity-tilt
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2647 of 2647; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess forward return on forecast, rising-calm grid bars: 0.00266306; OLS slope t: 2.33 (threshold: confirm: slope t >= 2 with the supporting check passing; reject: slope t <= -2; at least 100 grid cases in rising calm across at least 4 coins)
- Supporting check: mean excess return, forecast > 0 minus forecast 0: 0.0307411, passed: True
- Counts: grid cases in the regime: 482, coins: 23, grid cases with forecast above 0: 265, grid cases with forecast 0: 217
- Decided by: The slope's t is 2 or more and the supporting check passes.
- Reading: The coin's mean 10-bar return is the mean over the non-overlapping grid of all its windows (all regimes), a grid case needs its forward close inside the window, the plan's 'fewer cases' rule is reported as not observable, and a supporting check with an empty group counts as failed.
- Size: unusual move +2.95 % (t 2.46, the cases of one day together: 271 days) per case over 10 bars, 0.176 of the coin's usual move (16.68 %); normal drift in its direction +1.48 %, total +4.43 %; 359 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-01.e1_up-day-volume-intensity-tilt_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/common/backtests/133-01.e1_up-day-volume-intensity-tilt_1d`
Measure: `measure.py`
