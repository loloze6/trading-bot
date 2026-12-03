---
plan: 103-03_aged-agitation-decline-rise_1d
idea: 103-03_aged-agitation-decline-rise
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1438 of 1438; 90 % needed).
Evidence:
- Main measure: slope of excess 5-bar return on forecast: 0.00171018; day-clustered OLS slope t: 1.44746 (threshold: confirm: slope > 0 with t >= 2 (and supporting check passes); reject: slope < 0 with t <= -2)
- Supporting check: regime-day Sharpe of book minus holding, before costs: 0.353647, passed: True
- Counts: non-overlapping cases: 276, separate falling agitated periods: 47
- Decided by: The slope's t lies between -2 and 2.
- Reading: Situation = bars with regime_trend 'falling' and regime_agitation 'agitated' and a raw agit_age above 0, side long; the slope is pooled OLS of the excess 5-bar return on the forecast with its t from a day-clustered standard error (scores summed per day, G/(G-1) correction); the coin's mean 5-bar return uses all bars of its non-overlapping grids; a falling agitated period is a contiguous run of regime bars within one coin's window; the supporting check uses position x next-close return on regime days.
- Size: unusual move +0.75 % (t 0.91, the cases of one day together: 85 days) per case over 5 bars, 0.059 of the coin's usual move (10.06 %); normal drift in its direction +0.38 %, total +1.13 %; 101 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.447 (not below 1), 276 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/103-03_aged-agitation-decline-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/103-03_aged-agitation-decline-rise_1d`
Measure: `measure.py`
