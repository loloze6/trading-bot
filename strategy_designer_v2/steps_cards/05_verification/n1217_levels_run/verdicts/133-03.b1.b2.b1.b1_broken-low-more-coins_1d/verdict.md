---
plan: 133-03.b1.b2.b1.b1_broken-low-more-coins_1d
idea: 133-03.b1.b2.b1.b1_broken-low-more-coins
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean short-side 10-bar excess move over holding, per case: 0.0174166; t with cases summed per day: 2.38279 (threshold: confirm: mean > 0 with t >= 2 and check > 0; reject: mean < 0 with t <= -2; at least 30 distinct case days)
- Supporting check: upper minus lower |forecast| half, mean excess move: 0.000609043, passed: True
- Counts: distinct case days: 516, cases: 696
- Decided by: The mean is above 0 with t >= 2 and the supporting check is above 0.
- Reading: A case is the first bar of each 10-bar grid cell (from each window's first row) where the detector's regime is 'trending' and the short forecast rises at least 2 points from its lowest level since its last bet; the t clusters deviations by UTC day with a G/(G-1) correction; the supporting check splits at the median |forecast| with ties in the lower half; the 90-day touch count is recomputed from prices where the window holds 90 bars, otherwise the recorded detector regime stands in for it.
- Size: unusual move +1.74 % (t 2.39, the cases of one day together: 516 days) per case over 10 bars, 0.098 of the coin's usual move (16.98 %); normal drift in its direction -1.42 %, total +0.32 %; 696 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.005414 on the check half (2022 onward) against +0.01742 on every window
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-03.b1.b2.b1.b1_broken-low-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b1.b2.b1.b1_broken-low-more-coins_1d`
Measure: `measure.py`
