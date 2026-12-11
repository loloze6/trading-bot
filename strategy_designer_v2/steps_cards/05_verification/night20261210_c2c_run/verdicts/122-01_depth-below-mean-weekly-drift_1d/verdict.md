---
plan: 122-01_depth-below-mean-weekly-drift_1d
idea: 122-01_depth-below-mean-weekly-drift
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2578 of 2578; 90 % needed).
Evidence:
- Main measure: OLS slope of 7-day excess return on forecast: 0.00107804; OLS slope t: 1.11135 (threshold: confirm: slope > 0 with t >= 2 (and check passes); reject: slope < 0 with t <= -2; otherwise inconclusive; at least 30 non-overlapping cases)
- Supporting check: mean excess 7-day return x short sign (-1) > 0: -0.00826318, passed: False
- Counts: non-overlapping cases: 365
- Decided by: The slope's t lies between -2 and 2: inconclusive.
- Reading: Cases are grid bars (positions 0, 7, 14, ... of each window, with the 7-bar return inside the window) where regime_trend is 'falling', regime_agitation is 'agitated' and forecast < 0; the coin's mean 7-day return is taken over the same non-overlapping grid of all its windows; the slope's t is the ordinary OLS t; the plan's minimum of 30 cases is applied as 'not observable'.
- Size: unusual move -0.12 % (t -0.11, the cases of one day together: 138 days) per case over 7 bars, -0.016 of the coin's usual move (13.90 %); normal drift in its direction -0.76 %, total -0.88 %; 194 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.111 (not below 1), 365 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/122-01_depth-below-mean-weekly-drift_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/122-01_depth-below-mean-weekly-drift_1d`
Measure: `measure.py`
