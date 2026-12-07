---
plan: 103-03.b1.e1_aged-downtrend-agitated-rebound_1d
idea: 103-03.b1.e1_aged-downtrend-agitated-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2061 of 2061; 90 % needed).
Evidence:
- Main measure: forecast slope of 5-day return minus coin drift, regime bars with forecast > 0, t clustered by day: -0.00102454; OLS slope t, clustered by day: -1.1707 (threshold: confirm t >= 2 (with supporting check), reject t <= -2, else inconclusive)
- Supporting check: forecast slope with % depth below 200-day SMA as second regressor: -0.00160196, passed: False
- Counts: grid cases in the regime: 397, distinct days: 165
- Decided by: Inconclusive rule: the forecast slope t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.171 (below 1), 397 cases (30 needed).
- Reading: Situation bars are those with below_age raw value < 0 and forecast > 0; the regime filter uses regime_trend == 'falling' and regime_agitation == 'agitated'; the 200-day SMA for depth is computed on each coin's closes joined only across time-contiguous windows (no hole over one missing day), rows without 200 closes left out; OLS with intercept, CR1 day-clustered t.
- Size: unusual move +0.10 % (t 0.12, the cases of one day together: 110 days) per case over 5 bars, 0.021 of the coin's usual move (11.48 %); normal drift in its direction +0.67 %, total +0.77 %; 141 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.171 (below 1), 397 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/103-03.b1.e1_aged-downtrend-agitated-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/103-03.b1.e1_aged-downtrend-agitated-rebound_1d`
Measure: `measure.py`
