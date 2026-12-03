---
plan: 050-01.b1.b1.b1_calm-downtrend-falls-more-coins_1d
idea: 050-01.b1.b1.b1_calm-downtrend-falls-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (935 of 935; 90 % needed).
Evidence:
- Main measure: mean short-signed unusual 5-bar move on forecast<0 grid cases: 0.00334839; t of the mean, same-day cases taken together: 0.28577 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of short-signed unusual move on |forecast|: 0.00255704, passed: True
- Counts: grid cases: 194, independent cases (same-day cases merged): 94
- Decided by: The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.286 (below 1), 94 cases (30 needed).
- Reading: Agreement is the share of bars with forecast != 0 whose 7-day volatility-scaled return (recorded scaled_fall raw value, recomputed from closes where missing) is <= -1 with a negative forecast; the day-clustered t uses per-day summed deviations with a D/(D-1) correction, independent cases are the distinct days of grid cases, the slope is an OLS of the short-signed unusual move on |forecast|, and the plan's minimum of 30 independent cases is applied as 'not observable'.
- Size: unusual move +1.31 % (t 1.49, the cases of one day together: 187 days) per case over 5 bars, 0.124 of the coin's usual move (11.22 %); normal drift in its direction -0.34 %, total +0.97 %; 282 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.286 (below 1), 94 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/050-01.b1.b1.b1_calm-downtrend-falls-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/050-01.b1.b1.b1_calm-downtrend-falls-more-coins_1d`
Measure: `measure.py`
