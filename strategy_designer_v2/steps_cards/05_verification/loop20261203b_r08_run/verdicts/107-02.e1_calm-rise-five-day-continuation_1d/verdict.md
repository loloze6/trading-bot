---
plan: 107-02.e1_calm-rise-five-day-continuation_1d
idea: 107-02.e1_calm-rise-five-day-continuation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1369 of 1369; 90 % needed).
Evidence:
- Main measure: t of the OLS slope of 10-bar excess return on the recorded forecast, rising-calm grid cases: 0.000982576; OLS slope t: 0.73977 (threshold: confirm if t >= 2 and forecast-weighted excess > 0; reject if t <= -2; else inconclusive)
- Supporting check: forecast-weighted mean excess 10-bar return of cases with forecast > 0: -0.00666471, passed: False
- Counts: grid cases in rising calm: 248, grid cases in rising calm with forecast > 0: 131
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.740 (below 1), 131 cases (30 needed).
- Reading: Cases are the bars at positions 0, 10, 20, ... of each window with regime_trend 'rising' and regime_agitation 'calm' and a full 10-bar forward return inside the window; the coin's mean 10-bar return is taken on the same non-overlapping grid over all its windows and all regimes; the t is the ordinary OLS slope over its standard error; the plan's 'fewer cases -> inconclusive' minimum is reported as 'not observable' as the workflow requires.
- Size: unusual move -1.97 % (t -1.83, the cases of one day together: 174 days) per case over 10 bars, -0.150 of the coin's usual move (15.20 %); normal drift in its direction +1.44 %, total -0.54 %; 239 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.740 (below 1), 131 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r08_run/plans/107-02.e1_calm-rise-five-day-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r08_run/backtests/107-02.e1_calm-rise-five-day-continuation_1d`
Measure: `measure.py`
