---
plan: 098-02.g1_calm-uptrend-high-close-fade_1d
idea: 098-02.g1_calm-uptrend-high-close-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2952 of 2952; 90 % needed).
Evidence:
- Main measure: OLS slope of 2-bar excess return on short size (-forecast), rising calm grid bars: -0.000266826; OLS slope t: -0.937722 (threshold: confirm: slope < 0 with t <= -2 and top-third mean excess < 0; reject: slope > 0 with t >= +2)
- Supporting check: mean excess 2-bar return of the top third of short size: -0.00141844, passed: True
- Counts: independent grid cases in the regime: 1457, cases in the top third: 486
- Decided by: The slope's t lies between -2 and +2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.938 (below 1), 486 cases (30 needed).
- Reading: The grid uses every 2nd row from each window's first row; cases are rising-calm grid bars with a non-missing forecast (forecast 0 included as short size 0); the normal drift is the coin's mean non-overlapping 2-bar return over all its windows; the top third is the ceil(n/3) cases with the largest short size; the slope's t is the ordinary OLS t pooled over all coins; too few cases gives 'not observable'.
- Size: unusual move +0.02 % (t 0.08, the cases of one day together: 646 days) per case over 2 bars, 0.020 of the coin's usual move (6.69 %); normal drift in its direction -0.28 %, total -0.26 %; 1084 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.938 (below 1), 486 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/098-02.g1_calm-uptrend-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/098-02.g1_calm-uptrend-high-close-fade_1d`
Measure: `measure.py`
