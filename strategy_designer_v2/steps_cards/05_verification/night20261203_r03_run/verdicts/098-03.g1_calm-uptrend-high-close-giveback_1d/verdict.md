---
plan: 098-03.g1_calm-uptrend-high-close-giveback_1d
idea: 098-03.g1_calm-uptrend-high-close-giveback
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2952 of 2952; 90 % needed).
Evidence:
- Main measure: clustered-by-day t of the slope of 2-bar excess return on short size (-forecast), rising calm: -0.779688; slope t, cases of a day summed: -0.779688 (threshold: confirm: slope < 0 with t <= -2 and top-fifth mean excess < 0; reject: slope > 0 with t >= +2)
- Supporting check: top-fifth-by-short mean excess 2-day return < 0: -2.23153e-05, passed: True
- Counts: independent grid cases in rising calm: 1457, distinct days: 682
- Decided by: The slope's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction +0.780 (below 1), 1457 cases (30 needed).
- Reading: Situation bars are those whose recorded raw close location (recomputed from prices where missing) matches (close-low)/(high-low) and is above 0, active on the short side; the coin's mean 2-day return is taken over the non-overlapping grid of all its windows (all regimes); the slope's t uses OLS with score contributions summed per day (CR1 factor G/(G-1)); grid cases in rising calm with forecast 0 are kept as short size 0; the top fifth is the floor(n/5) cases with the largest short (stable sort, ties by record order).
- Size: unusual move +0.02 % (t 0.08, the cases of one day together: 646 days) per case over 2 bars, 0.020 of the coin's usual move (6.69 %); normal drift in its direction -0.28 %, total -0.26 %; 1084 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.780 (below 1), 1457 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/098-03.g1_calm-uptrend-high-close-giveback_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/098-03.g1_calm-uptrend-high-close-giveback_1d`
Measure: `measure.py`
