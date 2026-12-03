---
plan: 040-02.b1_calm-downtrend-falls-continue-all-coins_1d
idea: 040-02.b1_calm-downtrend-falls-continue-all-coins
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (3103 of 3103; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar decline after forecast < 0 (sign flipped, vs coin's mean 3-bar return): 0.000546823; t of the mean, days taken together: 0.145074 (threshold: t (days taken together) >= 2 confirms; <= -2 rejects)
- Supporting check: larger-minus-smaller |forecast| half mean excess decline (Welch t): 0.00556491, passed: True
- Counts: independent grid cases: 987, days: 371, larger half cases: 493, smaller half cases: 494
- Decided by: The main-measure t is between -2 and 2 (or undefined) and no reject rule is met. No effect (common/verdicts.md): t in the idea's direction +0.145 (below 1), 493 cases (30 needed).
- Reading: Cases are grid bars (positions 0,3,6,... of each window) with forecast < 0 and a close 3 bars later in the same window; the coin's mean is its mean grid 3-bar return over all windows; the t sums each day's deviations and takes the ordinary t of those daily sums; the larger half is |forecast| strictly above the median, the smaller half the rest; fewer than 30 cases gives 'not observable'.
- Size: unusual move +0.16 % (t 0.47, the cases of one day together: 507 days) per case over 3 bars, 0.020 of the coin's usual move (8.36 %); normal drift in its direction -0.21 %, total -0.05 %; 1071 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.145 (below 1), 493 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/040-02.b1_calm-downtrend-falls-continue-all-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/040-02.b1_calm-downtrend-falls-continue-all-coins_1d`
Measure: `measure.py`
