---
plan: 107-01.b1_lower-shadow-rebound-more-coins_1d
idea: 107-01.b1_lower-shadow-rebound-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3266 of 3266; 90 % needed).
Evidence:
- Main measure: t of slope of 3-day excess return on forecast (regime bars, 3-bar grid, day-clustered): 1.99288; day-clustered OLS slope t: 1.99288 (threshold: t >= 2 confirms (with positive top-third excess); t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean excess 3-day return of top-third forecast cases: 0.00510109, passed: True
- Counts: independent cases: 1095, distinct days: 480
- Decided by: Inconclusive rule: the slope's t lies between -2 and 2.
- Reading: Situation = bars whose raw lower-wick value (recorded, else recomputed from prices) is above 0, expected side long (forecast > 0); cases = grid bars (positions 0,3,6,... per window) where regime_trend is rising and regime_agitation agitated with a recorded post_pipeline_value and a full 3-bar return in the window; coin mean = mean 3-day grid return over all its windows; slope t = OLS with intercept and day-clustered standard errors (CR1 small-sample correction); top third = the ceil(n/3) cases with the largest forecast (stable order on ties); minimum counts below 100 cases or 50 days give 'not observable'.
- Size: unusual move -0.32 % (t -0.60, the cases of one day together: 579 days) per case over 3 bars, -0.030 of the coin's usual move (8.90 %); normal drift in its direction +0.47 %, total +0.14 %; 977 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.993 (not below 1), 1095 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r06_run/plans/107-01.b1_lower-shadow-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/107-01.b1_lower-shadow-rebound-more-coins_1d`
Measure: `measure.py`
