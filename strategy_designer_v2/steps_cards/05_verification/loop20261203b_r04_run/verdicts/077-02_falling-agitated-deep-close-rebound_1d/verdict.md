---
plan: 077-02_falling-agitated-deep-close-rebound_1d
idea: 077-02_falling-agitated-deep-close-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2432 of 2432; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 3-day return on forecast (in-regime grid bars, forecast > 0): 0.000761858; OLS slope t: 1.41327 (threshold: confirm: slope > 0 with t >= 2 and forecast-weighted mean excess > 0; reject: slope < 0 with t <= -2)
- Supporting check: forecast-weighted mean excess 3-day return > 0: 0.00517775, passed: True
- Counts: grid cases in the regime: 788, active bars: 2432
- Decided by: The slope's t lies between -2 and 2 (or cannot be computed), which is inconclusive.
- Reading: Situation = raw depth (last_history_value, recomputed from the window's prices where not recorded; bars where neither exists are left out) below 0 with a positive forecast; in-regime = regime_trend 'falling' and regime_agitation 'agitated'; the coin's mean 3-day return is over its non-overlapping grid bars of all windows; the regression is OLS with intercept and slope t from its standard error; fewer than 50 in-regime grid cases is reported as not observable per the workflow.
- Size: unusual move +0.36 % (t 0.78, the cases of one day together: 292 days) per case over 3 bars, 0.044 of the coin's usual move (8.36 %); normal drift in its direction +0.34 %, total +0.71 %; 466 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.413 (not below 1), 788 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/077-02_falling-agitated-deep-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/077-02_falling-agitated-deep-close-rebound_1d`
Measure: `measure.py`
