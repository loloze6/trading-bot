---
plan: 133-05_negative-funding-precedes-rise_1d
idea: 133-05_negative-funding-precedes-rise
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean excess 5-bar return over cases with forecast > 0: 0.00384493; t of the weighted mean, cases of one day summed: 0.580516 (threshold: confirm: positive with t >= 2 and slope > 0; reject: negative with t <= -2)
- Supporting check: OLS slope of excess 5-bar return on forecast: 0.000599062, passed: True
- Counts: cases: 1143, distinct days with cases: 288
- Decided by: The t lies between -2 and 2, which is inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.581 (below 1), 288 cases (30 needed).
- Reading: Cases are grid bars at positions 0, 5, 10, ... of each window with forecast > 0 and a 5-bar forward close inside the window; the coin's mean 5-bar return pools the same grid over all its windows; the t of the weighted mean uses a day-clustered standard error (per-day sums of w*(x - mean), scaled by K/(K-1)); the situation is the raw component value > 0 (funding_rate < 0 where the raw value is missing); the plan's 'fewer than 30 distinct days' rule is treated as a minimum count, so it gives 'not observable'.
- Size: unusual move -0.08 % (t -0.19, the cases of one day together: 771 days) per case over 5 bars, -0.007 of the coin's usual move (12.01 %); normal drift in its direction +0.65 %, total +0.57 %; 1555 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.581 (below 1), 288 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-05_negative-funding-precedes-rise_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05_negative-funding-precedes-rise_1d`
Measure: `measure.py`
