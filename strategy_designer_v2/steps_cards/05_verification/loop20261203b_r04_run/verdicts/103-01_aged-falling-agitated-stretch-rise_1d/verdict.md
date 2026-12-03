---
plan: 103-01_aged-falling-agitated-stretch-rise_1d
idea: 103-01_aged-falling-agitated-stretch-rise
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1438 of 1438; 90 % needed).
Evidence:
- Main measure: day-clustered t of slope of 5-bar excess return (vs holding) on post_pipeline_value: 0.00199103; day-clustered OLS slope t: 1.31782 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; min 40 grid cases on 20 distinct days)
- Supporting check: none
- Counts: grid cases: 276, distinct days: 161
- Decided by: Inconclusive rule met: the slope's t lies between -2 and 2.
- Reading: Grid = positions 0,5,10,... of each window with a full 5-bar forward return inside the window; holding = coin's mean 5-bar return over all grid bars of all its windows; regime = regime_trend 'falling' and regime_agitation 'agitated'; slope from OLS with intercept, t with standard errors clustered by UTC day (small-sample corrected).
- Size: unusual move -0.01 % (t -0.01, the cases of one day together: 66 days) per case over 5 bars, -0.001 of the coin's usual move (10.06 %); normal drift in its direction +0.38 %, total +0.36 %; 82 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.318 (not below 1), 276 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/103-01_aged-falling-agitated-stretch-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/103-01_aged-falling-agitated-stretch-rise_1d`
Measure: `measure.py`
