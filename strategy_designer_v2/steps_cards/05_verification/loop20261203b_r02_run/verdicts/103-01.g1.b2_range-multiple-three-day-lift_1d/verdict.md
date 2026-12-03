---
plan: 103-01.g1.b2_range-multiple-three-day-lift_1d
idea: 103-01.g1.b2_range-multiple-three-day-lift
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1305 of 1305; 90 % needed).
Evidence:
- Main measure: t of the slope of the 3-bar excess return over holding on the day's range multiple, choppy calm grid bars, same-day cases summed: 3.02306; slope t, day-clustered (same-day cases summed): 3.02306 (threshold: confirm if slope t >= 2 with the supporting check passing; reject if slope t <= -2; inconclusive otherwise or with fewer than 100 grid cases or 60 distinct days)
- Supporting check: mean 3-bar excess return over holding on grid cases with forecast > 0: 0.00718019, passed: True
- Counts: grid cases: 909, distinct days in the regime: 431, grid cases with forecast above 0: 422
- Decided by: Slope t >= 2 and the mean excess return where the book is long is above 0: the confirm rule.
- Reading: Same-day cases are summed by a day-clustered standard error of the OLS slope (per-day sums of x-deviation times residual, G/(G-1) correction); the regime is read on the grid bar itself, holding is each coin's mean 3-bar grid return over all its windows, distinct days count the UTC dates of the regime grid cases, missing raw values are recomputed from high-low, and the plan's 'too few cases' inconclusive is reported as not observable.
- Size: unusual move +0.42 % (t 0.94, the cases of one day together: 408 days) per case over 3 bars, 0.040 of the coin's usual move (8.36 %); normal drift in its direction +0.32 %, total +0.74 %; 598 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +2.75 on the check half (2022 onward) against +3.023 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-01.g1.b2_range-multiple-three-day-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-01.g1.b2_range-multiple-three-day-lift_1d`
Measure: `measure.py`
