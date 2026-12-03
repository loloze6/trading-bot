---
plan: 032-02.b1_calm-fall-depth-more-coins_1d
idea: 032-02.b1_calm-fall-depth-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (5585 of 5585; 90 % needed).
Evidence:
- Main measure: 3-bar forward return, deepest depth third minus shallowest third: -0.00698343; Welch t: -1.79962 (threshold: confirm: deepest-minus-shallowest < 0 with Welch t <= -2 (and supporting check passes); reject: difference > 0 with Welch t >= +2; otherwise inconclusive; each compared third >= 30 grid cases on >= 30 distinct days)
- Supporting check: deepest third mean 3-bar return minus coin's normal 3-bar drift, below 0: -0.000371174, passed: True
- Counts: grid cases, deepest third: 644, grid cases, shallowest third: 644, distinct days, deepest third: 299, distinct days, shallowest third: 301, in-regime grid cases: 1931
- Decided by: The Welch t lies strictly between -2 and +2 (or its sign disagrees with the difference), which is inconclusive.
- Reading: Situation bars are bars with regime_trend 'falling' and regime_agitation 'calm' and a recorded depth (recomputed from the window's closes over 30 bars when missing) strictly below 0, expected side short; the grid is positions 0,3,6,... of each window, and the sample keeps its in-regime rows with a recorded depth and a 3-bar return inside the window; terciles are the pooled 1/3 and 2/3 quantiles of depth (deepest = depth <= the 1/3 quantile, shallowest = depth >= the 2/3 quantile, ties kept in); the coin's normal drift is the mean 3-bar return on the same grid over all bars of all its windows; the 30 distinct days minimum is applied to each compared third's own cases.
- Size: unusual move +0.31 % (t 0.81, the cases of one day together: 464 days) per case over 3 bars, 0.037 of the coin's usual move (8.36 %); normal drift in its direction -0.20 %, total +0.11 %; 877 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.800 (not below 1), 644 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/032-02.b1_calm-fall-depth-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/032-02.b1_calm-fall-depth-more-coins_1d`
Measure: `measure.py`
