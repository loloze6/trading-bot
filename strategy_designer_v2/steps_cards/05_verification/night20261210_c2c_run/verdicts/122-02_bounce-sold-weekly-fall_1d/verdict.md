---
plan: 122-02_bounce-sold-weekly-fall_1d
idea: 122-02_bounce-sold-weekly-fall
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1360 of 1360; 90 % needed).
Evidence:
- Main measure: OLS slope of 7-bar forward return minus normal drift on |forecast|: -0.00171535; OLS slope t: -1.31812 (threshold: confirm: slope < 0 with t <= -2 and supporting check > 0; reject: slope > 0 with t >= +2)
- Supporting check: |forecast|-weighted mean short-side excess return, -(fwd - drift): -0.00669715, passed: False
- Counts: grid cases across coins: 195
- Decided by: The slope's t lies between -2 and +2, which the plan calls inconclusive.
- Reading: Cases are grid bars (positions 0,7,14,... of each window) with forecast < 0, regime_trend 'falling' and regime_agitation 'agitated' and a 7-bar forward return inside the window; each coin's drift is its mean 7-bar return on the same grid over all its windows; the slope t is the OLS t (slope/stderr).
- Size: unusual move -0.20 % (t -0.22, the cases of one day together: 189 days) per case over 7 bars, -0.023 of the coin's usual move (13.90 %); normal drift in its direction -0.81 %, total -1.01 %; 342 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.318 (not below 1), 195 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/122-02_bounce-sold-weekly-fall_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/122-02_bounce-sold-weekly-fall_1d`
Measure: `measure.py`
