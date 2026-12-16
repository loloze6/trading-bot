---
plan: 133-01.e1_up-day-volume-intensity-tilt_1d
idea: 133-01.e1_up-day-volume-intensity-tilt
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1703 of 1703; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess forward return on forecast, rising-calm grid bars: 0.00368658; OLS slope t: 2.33824 (threshold: confirm: slope t >= 2 with the supporting check passing; reject: slope t <= -2; at least 100 grid cases in rising calm across at least 4 coins)
- Supporting check: mean excess return, forecast > 0 minus forecast 0: 0.0460459, passed: True
- Counts: grid cases in the regime: 301, coins: 12, grid cases with forecast above 0: 167, grid cases with forecast 0: 134
- Decided by: The slope's t is 2 or more and the supporting check passes.
- Reading: The coin's mean 10-bar return is the mean over the non-overlapping grid of all its windows (all regimes), a grid case needs its forward close inside the window, the plan's 'fewer cases' rule is reported as not observable, and a supporting check with an empty group counts as failed.
- Size: unusual move +4.99 % (t 2.87, the cases of one day together: 179 days) per case over 10 bars, 0.290 of the coin's usual move (17.10 %); normal drift in its direction +1.80 %, total +6.79 %; 224 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (71 cases, None days)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-01.e1_up-day-volume-intensity-tilt_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-01.e1_up-day-volume-intensity-tilt_1d`
Measure: `measure.py`
