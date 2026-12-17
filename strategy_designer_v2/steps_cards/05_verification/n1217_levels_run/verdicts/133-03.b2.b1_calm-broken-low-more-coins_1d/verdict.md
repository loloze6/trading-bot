---
plan: 133-03.b2.b1_calm-broken-low-more-coins_1d
idea: 133-03.b2.b1_calm-broken-low-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (2250 of 2250; 90 % needed).
Evidence:
- Main measure: mean unusual 10-bar fall per short case: 0.0116781; t of the mean, cases of one day summed: 1.3235 (threshold: confirm: mean unusual fall > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual fall, larger-forecast half minus smaller half: 0.00369823, passed: True
- Counts: cases: 357, distinct days: 280
- Decided by: The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive.
- Reading: Situation read as regime == 'mean_reversion' (touches >= 3) with a positive raw break depth and a negative forecast; a case is the first short bet (rise of >= 2 in short forecast size from its low since the last bet) in each 10-bar grid cell from each window's first row, cases without 10 later bars in the window are dropped, the t is the mean over its standard error of the per-day summed deviations, the halves split as size > median vs size <= median of |forecast| at the case, no extra calm filter is applied (the forecast is already 0 outside calm), and fewer than 30 cases or 30 days gives 'not observable'.
- Size: unusual move +1.17 % (t 1.33, the cases of one day together: 280 days) per case over 10 bars, 0.075 of the coin's usual move (16.70 %); normal drift in its direction -0.77 %, total +0.40 %; 357 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.323 (not below 1), 357 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-03.b2.b1_calm-broken-low-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b2.b1_calm-broken-low-more-coins_1d`
Measure: `measure.py`
