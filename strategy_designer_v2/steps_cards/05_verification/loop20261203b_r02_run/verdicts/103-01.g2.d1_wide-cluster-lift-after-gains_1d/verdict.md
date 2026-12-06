---
plan: 103-01.g2.d1_wide-cluster-lift-after-gains_1d
idea: 103-01.g2.d1_wide-cluster-lift-after-gains
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (923 of 923; 90 % needed).
Evidence:
- Main measure: slope of excess 3-day forward return on forecast, regime grid bars pooled: 0.000791502; OLS slope t: 1.48868 (threshold: confirm if t >= 2 (with check), reject if t <= -2)
- Supporting check: forecast-weighted mean excess 3-day return on grid bars with forecast > 0: 0.00938453, passed: True
- Counts: grid bars in the regime: 485, grid bars in the regime with forecast > 0: 306
- Decided by: The slope's t is between -2 and 2.
- Reading: Situation = 20-day close return > 0 and raw 3/20 mean-range ratio minus 1 > 0 (standardise only scales, so sign is kept), on the long side; bars whose 20-day return cannot be computed inside the window are left out of the check; regime sample = grid bars whose detector column `regime` is 'trending'; coin mean 3-day return = mean over all grid bars of all its windows; OLS with intercept, pooled over coins; the plan's minimum counts are reported as 'not observable' per the workflow.
- Size: unusual move +0.98 % (t 1.49, the cases of one day together: 207 days) per case over 3 bars, 0.096 of the coin's usual move (8.36 %); normal drift in its direction +0.29 %, total +1.27 %; 268 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.489 (not below 1), 306 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-01.g2.d1_wide-cluster-lift-after-gains_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-01.g2.d1_wide-cluster-lift-after-gains_1d`
Measure: `measure.py`
