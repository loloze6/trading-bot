---
plan: 107-02.e1.e1.e1_calm-swing-scaled-week-continues_1d
idea: 107-02.e1.e1.e1_calm-swing-scaled-week-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1369 of 1369; 90 % needed).
Evidence:
- Main measure: slope of 10-bar excess return (over holding) on forecast, rising calm grid cases: 0.00135781; date-clustered t of slope: 0.552137 (threshold: confirm: t >= 2 with mean excess of forecast > 0 cases above 0 and >= 30 such cases; reject: t <= -2)
- Supporting check: mean excess 10-bar return of forecast > 0 grid cases above 0: -0.0153938, passed: False
- Counts: grid cases with forecast > 0: 131, regime grid cases in total: 248
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.552 (below 1), 131 cases (30 needed).
- Reading: Situation = raw scaled 5-day rise > 0 on the long side (raw from last_history_value, recomputed from closes where missing, unrecoverable counted as disagreement); holding = coin's mean 10-bar return over all grid bars of all its windows; slope by OLS with intercept and CR1 date-clustered standard errors (clusters = UTC dates); cases need non-missing forecast and forward return.
- Size: unusual move -1.94 % (t -1.77, the cases of one day together: 172 days) per case over 10 bars, -0.149 of the coin's usual move (15.20 %); normal drift in its direction +1.44 %, total -0.50 %; 234 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.552 (below 1), 131 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r08_run/plans/107-02.e1.e1.e1_calm-swing-scaled-week-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r08_run/backtests/107-02.e1.e1.e1_calm-swing-scaled-week-continues_1d`
Measure: `measure.py`
