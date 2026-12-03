---
plan: 047-03_falling-agitated-range-scaled-rebound_1d
idea: 047-03_falling-agitated-range-scaled-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar return of in-regime long cases (vs coin's mean 3-bar return): 0.00211167; t of the mean, cases of one day summed: 0.381666 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess 3-bar return on post_pipeline_value: 0.00192242, passed: True
- Counts: distinct case days: 175, cases: 349
- Decided by: Inconclusive: the main t is between -2 and 2 and no reject rule holds. No effect (common/verdicts.md): t in the idea's direction +0.382 (below 1), 175 cases (30 needed).
- Reading: Situation = component raw value > 0 (a down close; from prices where the raw value is not recorded) with forecast > 0; cases are grid bars (0,3,6,... per window) with a full 3-bar forward return in the window, regime_trend 'falling' and regime_agitation 'agitated', forecast > 0; the coin's mean is the mean of its non-overlapping grid 3-bar returns over all its windows; main t is day-clustered (deviations summed per UTC day, G/(G-1) correction); the slope t is the ordinary OLS t on cases with a recorded post_pipeline_value; case days are distinct UTC dates.
- Size: unusual move +0.38 % (t 0.86, the cases of one day together: 338 days) per case over 3 bars, 0.050 of the coin's usual move (8.36 %); normal drift in its direction +0.33 %, total +0.71 %; 604 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.382 (below 1), 175 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/047-03_falling-agitated-range-scaled-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/047-03_falling-agitated-range-scaled-rebound_1d`
Measure: `measure.py`
