---
plan: 134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days_1d
idea: 134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days
fit: adapted
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (210 of 210; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-side 20-bar excess move: 0.0666258; t of weighted mean, cases of a day summed: 2.84251 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: deep-half minus shallow-half mean short-side excess move > 0: 0.0468952, passed: True
- Counts: cases: 147, distinct days: 65
- Decided by: The weighted mean short-side excess move is above 0 with t >= 2 and the deep-minus-shallow check is > 0.
- Reading: Cases are the first bar with forecast < 0 in each 20-bar grid cell of each coin-window (one case per cell, as the workflow reads cases), the coin's mean 20-bar return is taken on the same non-overlapping grid over all its windows, the day-clustered t uses per-day sums of |forecast|-weighted deviations, the supporting check splits cases by the raw slide value (deeper = more negative, middle case dropped when odd) and compares unweighted means, and the situation check recomputes the lag-2 fall from closes accepting a 20-day vol ending on the fall day or the signal day, skipping active bars where it cannot be computed; the regime is not filtered here.
- Size: unusual move +5.47 % (t 1.84, the cases of one day together: 58 days) per case over 20 bars, 0.232 of the coin's usual move (23.63 %); normal drift in its direction -1.75 %, total +3.72 %; 132 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/common/backtests/134-01.g1.g1.g1.b1.b2_falling-calm-slide-twenty-days_1d`
Measure: `measure.py`
