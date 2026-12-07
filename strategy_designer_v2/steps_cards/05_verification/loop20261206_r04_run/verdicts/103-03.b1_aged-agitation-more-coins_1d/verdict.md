---
plan: 103-03.b1_aged-agitation-more-coins_1d
idea: 103-03.b1_aged-agitation-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1709 of 1709; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-day excess return on raw agitation age: 0.000138561; slope t, day-clustered: 1.5832 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 50 cases)
- Supporting check: none
- Counts: grid cases in the regime: 328, days: 156
- Decided by: The slope's t lies between -2 and 2 with at least 50 cases (inconclusive rule).
- Reading: Situation = bars with regime_trend 'falling' and regime_agitation 'agitated', expected side long; cases = falling-agitated bars at positions 0,5,10,... of each window with the raw agitation_age recorded and a close 5 bars later in the same window; normal drift = the coin's mean 5-bar return on that grid over all its windows; slope from OLS with intercept, t with day-clustered (CR1) standard errors; fewer than 50 cases is 'not observable'.
- Size: unusual move +0.15 % (t 0.18, the cases of one day together: 85 days) per case over 5 bars, 0.007 of the coin's usual move (11.46 %); normal drift in its direction +0.56 %, total +0.71 %; 101 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.583 (not below 1), 328 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/103-03.b1_aged-agitation-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/103-03.b1_aged-agitation-more-coins_1d`
Measure: `measure.py`
