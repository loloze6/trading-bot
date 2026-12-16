---
plan: 133-02.e2.e2_volume-backed-rise-continues_1d
idea: 133-02.e2.e2_volume-backed-rise-continues
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3856 of 3856; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-bar forward return on the forecast, rising calm bars, non-overlapping 5-bar grid: 0.00161745; OLS slope t: 2.52732 (threshold: confirm t >= 2 (with volume coefficient > 0); reject t <= -2; at least 100 non-overlapping in-regime cases)
- Supporting check: up/down volume coefficient in joint regression on both post_pipeline values: 0.000890688, passed: True
- Counts: non-overlapping in-regime cases: 979, cases with both components recorded (supporting check): 979
- Decided by: The slope has t >= 2 and the volume coefficient is above 0.
- Reading: Cases are the rising-calm bars (read from regime_trend and regime_agitation) on each window's grid 0, 5, 10, ... with a 5-bar return inside the window, pooled over coins in one OLS with intercept; holding is each coin's mean 5-bar return on the same grid over all its windows; bars with a missing post_pipeline_value are left out of the supporting regression.
- Size: unusual move +0.44 % (t 0.68, the cases of one day together: 398 days) per case over 5 bars, 0.034 of the coin's usual move (11.90 %); normal drift in its direction +0.78 %, total +1.22 %; 606 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-02.e2.e2_volume-backed-rise-continues_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/common/backtests/133-02.e2.e2_volume-backed-rise-continues_1d`
Measure: `measure.py`
