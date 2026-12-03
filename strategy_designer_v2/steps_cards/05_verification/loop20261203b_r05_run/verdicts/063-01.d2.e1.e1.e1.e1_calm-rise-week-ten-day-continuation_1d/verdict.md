---
plan: 063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation_1d
idea: 063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3006 of 3006; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar forward return minus coin's mean 10-bar return on the forecast, in-regime grid bars: 0.000921688; slope t, clustered by day: 0.81697 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 30 cases)
- Supporting check: none
- Counts: in-regime grid cases: 287, days: 132
- Decided by: Slope with |t| < 2 (or t not computable) on 287 cases (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.817 (below 1), 287 cases (30 needed).
- Reading: Situation = sign of the raw scaled_5d_move (5-day return sign from closes where it is missing) matching the forecast's sign on every nonzero-forecast bar; regime = regime_trend 'rising' and regime_agitation 'calm'; normal drift = mean 10-bar return on each coin's non-overlapping grid over all its windows; regression with an intercept, clustered-by-UTC-day standard errors with the CR1 small-sample factor; the count of 30 is the number of in-regime grid cases with a forward return.
- Size: unusual move -0.90 % (t -0.95, the cases of one day together: 235 days) per case over 10 bars, -0.067 of the coin's usual move (14.09 %); normal drift in its direction -0.00 %, total -0.90 %; 330 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.817 (below 1), 287 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation_1d`
Measure: `measure.py`
