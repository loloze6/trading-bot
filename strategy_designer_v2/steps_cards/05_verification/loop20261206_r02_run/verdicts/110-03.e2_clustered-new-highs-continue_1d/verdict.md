---
plan: 110-03.e2_clustered-new-highs-continue_1d
idea: 110-03.e2_clustered-new-highs-continue
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1890 of 1890; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 10-bar forward return on forecast (rising-calm grid cases, pooled): 0.00150224; OLS slope t: 1.26735 (threshold: confirm if slope t >= 2 and mean excess return of forecast>0 cases > 0; reject if slope t <= -2)
- Supporting check: mean excess 10-bar return of forecast > 0 cases: 0.0113605, passed: True
- Counts: grid cases in the regime: 299, grid cases with forecast > 0: 176
- Decided by: The slope's t is between -2 and 2.
- Reading: Grid is bars 0,10,20,... of each window with a full 10-bar forward return inside the window; holding is each coin's mean grid return over all its windows (all regimes); cases are grid bars whose regime_trend is rising and regime_agitation is calm; the slope t is the ordinary OLS t; the plan's minimum counts, if missed, give 'not observable'.
- Size: unusual move +0.69 % (t 0.45, the cases of one day together: 109 days) per case over 10 bars, 0.027 of the coin's usual move (16.91 %); normal drift in its direction +1.72 %, total +2.41 %; 131 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.267 (not below 1), 176 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/110-03.e2_clustered-new-highs-continue_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-03.e2_clustered-new-highs-continue_1d`
Measure: `measure.py`
