---
plan: 050-01.b1_calm-downtrend-fall-continuation-more-coins_1d
idea: 050-01.b1_calm-downtrend-fall-continuation-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (3268 of 3268; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean flipped 3-bar excess return (forward minus coin's mean 3-bar return, short side positive): 0.00553047; day-clustered t of the weighted mean: 1.13805 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: t <= -2)
- Supporting check: OLS slope of flipped excess return on |forecast|: 0.000457985, passed: True
- Counts: grid cases with forecast below 0: 1044, distinct days: 395
- Decided by: The t of the weighted mean flipped excess return lies between -2 and 2 (or is not computable), which the plan calls inconclusive.
- Reading: Grid cases are bars at positions 0,3,6,... of each window with forecast < 0 and a 3-bar forward return inside the window; the coin's mean 3-bar return is over the same grid on all its windows; the weighted t clusters the |forecast|-weighted deviations by UTC day (with a G/(G-1) correction); the slope is an unweighted OLS; the plan's minimum counts (30 cases, 20 days) are applied as 'not observable'.
- Size: unusual move +0.45 % (t 1.15, the cases of one day together: 475 days) per case over 3 bars, 0.055 of the coin's usual move (8.36 %); normal drift in its direction -0.19 %, total +0.26 %; 927 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.138 (not below 1), 1044 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/050-01.b1_calm-downtrend-fall-continuation-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/050-01.b1_calm-downtrend-fall-continuation-more-coins_1d`
Measure: `measure.py`
