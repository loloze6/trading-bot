---
plan: 077-01.b1.b2_choppy-calm-swing-momentum_1d
idea: 077-01.b1.b2_choppy-calm-swing-momentum
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (4230 of 4230; 90 % needed).
Evidence:
- Main measure: slope of 7-bar forward excess return (minus coin's normal 7-bar drift) on the forecast: 0.000659904; slope t (day-clustered): 0.998885 (threshold: t >= 2 confirms (with both sides carrying); t <= -2 rejects; else inconclusive)
- Supporting check: mean excess return >0 on longs and <0 on shorts (value: long mean minus short mean): 0.0154976, passed: True
- Counts: grid cases with nonzero forecast: 587, long cases: 315, short cases: 272, days with cases: 224
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.999 (below 1), 224 cases (30 needed).
- Reading: Situation = a nonzero 14-day swing-scaled move (raw last_history_value, recomputed from closes where missing) with forecast sign equal to its sign; drift = coin's mean 7-bar return over all grid bars of all its windows; slope by OLS with intercept on all grid cases, t from standard errors clustered by UTC day (cases of one day combined, G/(G-1) correction); the plan's 'fewer cases is inconclusive' minimum is reported as 'not observable' per the workflow; no extra regime filter beyond nonzero forecast.
- Size: unusual move +1.26 % (t 1.90, the cases of one day together: 391 days) per case over 7 bars, 0.094 of the coin's usual move (12.91 %); normal drift in its direction -0.01 %, total +1.25 %; 568 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.999 (below 1), 224 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_chopstretch_run/plans/077-01.b1.b2_choppy-calm-swing-momentum_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/common/backtests/077-01.b1.b2_choppy-calm-swing-momentum_1d`
Measure: `measure.py`
