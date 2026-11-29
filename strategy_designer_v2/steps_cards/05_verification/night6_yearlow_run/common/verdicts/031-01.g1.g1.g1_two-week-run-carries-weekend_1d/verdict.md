---
plan: 031-01.g1.g1.g1_two-week-run-carries-weekend_1d
idea: 031-01.g1.g1.g1_two-week-run-carries-weekend
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean position-weighted unusual weekend move (forecast/10 x (2-day return - coin mean 2-day return)): 0.00694969; t of the mean, cases of one Friday summed across coins: 3.18322 (threshold: confirm: mean > 0 with t >= 2 over >= 100 distinct Fridays and size check > 0; reject: mean < 0 with t <= -2 over >= 100 distinct Fridays)
- Supporting check: mean unusual move in forecast direction, upper minus lower half of |forecast|: 0.00418804, passed: True
- Counts: distinct Fridays: 548, Friday cases (coin x Friday): 7832
- Decided by: the mean weighted unusual move is above 0 with t >= 2 over at least 100 distinct Fridays, and the size check's difference is above 0.
- Reading: All regime-'trending' bars with a close two bars later in the same window are cases (forecast 0 included, weighing 0), the coin's mean 2-day return is taken on the non-overlapping 0,2,4,... grid of all its windows pooled, and the median split puts |forecast| above the median in the upper half and the rest in the lower half.
- Size: unusual move +0.67 % (t 3.60, the cases of one day together: 545 days) per case over 2 bars, 0.085 of the coin's usual move (7.64 %); normal drift in its direction +0.00 %, total +0.67 %; 6800 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g1_two-week-run-carries-weekend_1d.md`
Record: `steps_cards/04_backtest/night6_yearlow_run/common/backtests/031-01.g1.g1.g1_two-week-run-carries-weekend_1d`
Measure: `measure.py`
