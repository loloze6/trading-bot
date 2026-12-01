---
plan: 070-01.g1.d1.b1_deep-slide-run-break-fade-more-coins_1d
idea: 070-01.g1.d1.b1_deep-slide-run-break-fade-more-coins
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (300 of 300; 90 % needed).
Evidence:
- Main measure: mean short-direction unusual 1-day move: 0.012856; day-clustered t of the mean: 2.29258 (threshold: confirm: mean > 0 with t >= 2 over >= 30 cases on >= 30 distinct days and slope > 0; reject: mean < 0 with t <= -2 over >= 30 cases)
- Supporting check: slope of unusual move on abs(forecast): 0.0325345, passed: True
- Counts: cases: 297, distinct days: 164
- Decided by: Confirm rule: mean short-direction unusual move above 0 with t >= 2 over at least 30 cases on 30 days, and positive slope.
- Reading: Every bar with forecast below 0 is a case (the plan calls each a new short bet; horizon 1 bar so all are on the grid); the coin's drift is its mean close-to-close daily return over all its windows; the t is the day-clustered t (deviations summed per day, SE = sqrt(G/(G-1) * sum of squared day sums) / n); the slope is OLS of the unusual move on abs(forecast); the situation is an up close after two or more down closes in the same window, read from the raw component where fewer than 3 prior bars exist.
- Size: unusual move +1.29 % (t 2.30, the cases of one day together: 164 days) per case over 1 bars, 0.264 of the coin's usual move (5.13 %); normal drift in its direction -0.13 %, total +1.16 %; 297 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.004566 on the check folds against +0.01286 on every fold
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.g1.d1.b1_deep-slide-run-break-fade-more-coins_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/070-01.g1.d1.b1_deep-slide-run-break-fade-more-coins_1d`
Measure: `measure.py`
