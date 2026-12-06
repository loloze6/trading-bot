---
plan: 067-01.g2_calm-chop-scaled-fall-continues_1d
idea: 067-01.g2_calm-chop-scaled-fall-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1053 of 1053; 90 % needed).
Evidence:
- Main measure: mean short-signed excess 7-bar forward return on short-forecast grid bars: 0.0166453; t of mean (cases summed per day): 2.04379 (threshold: confirm: mean > 0 with t >= 2 and larger-|forecast| half beats smaller half; reject: mean < 0 with t <= -2)
- Supporting check: larger-|forecast| half mean minus smaller half mean: -0.00198884, passed: False
- Counts: grid cases with a short forecast: 153, distinct days: 87
- Decided by: t >= 2 but the larger-forecast half does not earn more than the smaller half, which the plan calls inconclusive.
- Reading: Grid = positions 0,7,14,... of each window; coin mean 7-bar return = mean of all its grid forward returns over all windows; value = mean over cases, t = ordinary t of the per-day sums of the short-signed excess returns; supporting split: larger half = |forecast| > median, smaller half = |forecast| <= median (check fails if a half is empty); too few cases gives 'not observable' per the workflow rule.
- Size: unusual move +2.42 % (t 2.87, the cases of one day together: 147 days) per case over 7 bars, 0.207 of the coin's usual move (12.30 %); normal drift in its direction -0.51 %, total +1.91 %; 184 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.044 (not below 1), 153 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/067-01.g2_calm-chop-scaled-fall-continues_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/067-01.g2_calm-chop-scaled-fall-continues_1d`
Measure: `measure.py`
