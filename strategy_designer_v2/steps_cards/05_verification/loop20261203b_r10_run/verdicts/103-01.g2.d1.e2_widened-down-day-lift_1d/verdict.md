---
plan: 103-01.g2.d1.e2_widened-down-day-lift_1d
idea: 103-01.g2.d1.e2_widened-down-day-lift
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (559 of 559; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x 2-bar excess return over holding, on cases (forecast > 0) of the 2-bar grid: 0.00592995; t of the mean, cases summed per day (day-clustered): 0.79125 (threshold: confirm: mean > 0 with day-clustered t >= 2 and upper-minus-lower > 0; reject: mean < 0 with t <= -2)
- Supporting check: upper-half minus lower-half mean excess return (split at median forecast): -0.00615323, passed: False
- Counts: cases: 273, distinct days carrying cases: 184
- Decided by: The main t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.791 (below 1), 184 cases (30 needed).
- Reading: Holding is each coin's mean 2-bar return on the same non-overlapping grid over all its windows; the split puts cases strictly above the median forecast in the upper half and strictly below in the lower half (ties excluded); a day is the UTC date of the case bar.
- Size: unusual move +0.43 % (t 0.99, the cases of one day together: 254 days) per case over 2 bars, 0.070 of the coin's usual move (7.02 %); normal drift in its direction +0.18 %, total +0.62 %; 348 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.791 (below 1), 184 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e2_widened-down-day-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/103-01.g2.d1.e2_widened-down-day-lift_1d`
Measure: `measure.py`
