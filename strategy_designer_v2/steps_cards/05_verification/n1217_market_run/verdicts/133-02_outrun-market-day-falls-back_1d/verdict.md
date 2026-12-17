---
plan: 133-02_outrun-market-day-falls-back_1d
idea: 133-02_outrun-market-day-falls-back
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean short-side 3-bar return minus the coin's mean 3-bar return: -0.0028495; day-clustered t of the weighted mean: -0.806747 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of drift-removed 3-bar return on forecast (> 0): -0.000569137, passed: False
- Counts: cases: 4185, distinct days: 1167
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.807 (below 1), 4185 cases (30 needed).
- Reading: Cases are grid bars (positions 0,3,6,... of each window) with forecast < 0 and a close 3 bars later in the same window, drift is the coin's mean 3-bar return on that grid over all its windows, the t is the weighted mean over a day-clustered standard error (weighted deviations summed per UTC day), the slope regresses the unsigned drift-removed return on the forecast, and a shortfall of the minimum counts is reported as 'not observable'.
- Size: unusual move +0.10 % (t 0.59, the cases of one day together: 2862 days) per case over 3 bars, 0.012 of the coin's usual move (9.00 %); normal drift in its direction -0.41 %, total -0.31 %; 6756 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.807 (below 1), 4185 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/133-02_outrun-market-day-falls-back_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-02_outrun-market-day-falls-back_1d`
Measure: `measure.py`
