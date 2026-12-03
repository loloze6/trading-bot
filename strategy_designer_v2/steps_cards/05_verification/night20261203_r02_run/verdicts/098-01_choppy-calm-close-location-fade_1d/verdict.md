---
plan: 098-01_choppy-calm-close-location-fade_1d
idea: 098-01_choppy-calm-close-location-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2512 of 2512; 90 % needed).
Evidence:
- Main measure: size-weighted short excess next-day gain on regime bars: 5.10556e-05; t of the mean, cases of one day summed: 0.0335007 (threshold: t >= 2 (day-clustered) with supporting check > 0 confirms; t <= -2 rejects)
- Supporting check: short excess gain, top third minus bottom third by short size: 0.00361715, passed: True
- Counts: regime bars: 2512, distinct days: 1249, bars in bottom third: 838, bars in middle third: 837, bars in top third: 837
- Decided by: The main measure's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.034 (below 1), 837 cases (30 needed).
- Reading: Regime bars are bars with regime_trend 'choppy' and regime_agitation 'calm' where close_loc is recorded and the next close in the same window exists; short size is -forecast; the day-clustered t sums each day's deviations from the mean (with D/(D-1) correction); thirds are equal-count rank splits by short size (stable sort), and the supporting check uses the unweighted short excess gain -(r - coin mean).
- Size: unusual move -0.07 % (t -0.34, the cases of one day together: 649 days) per case over 1 bars, -0.013 of the coin's usual move (4.63 %); normal drift in its direction -0.07 %, total -0.13 %; 1075 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.034 (below 1), 837 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/098-01_choppy-calm-close-location-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/098-01_choppy-calm-close-location-fade_1d`
Measure: `measure.py`
