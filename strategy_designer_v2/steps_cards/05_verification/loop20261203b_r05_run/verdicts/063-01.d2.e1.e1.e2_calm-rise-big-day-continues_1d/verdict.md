---
plan: 063-01.d2.e1.e1.e2_calm-rise-big-day-continues_1d
idea: 063-01.d2.e1.e1.e2_calm-rise-big-day-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1585 of 1585; 90 % needed).
Evidence:
- Main measure: slope of 10-day forward return minus normal drift on forecast, rising-calm grid bars: 0.00132526; OLS slope t: 1.00351 (threshold: confirm if slope t >= 2 and supporting check passes; reject if slope t <= -2)
- Supporting check: mean 10-day return minus drift on grid bars with forecast > 0: 0.00850113, passed: True
- Counts: grid bars in the regime: 287, grid bars in the regime with a forecast above 0: 142
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive.
- Reading: The normal drift is each coin's mean 10-bar return on the non-overlapping grid of all its windows (all regimes); the slope is a pooled OLS with intercept over all coins' rising-calm grid bars with a full 10-bar forward return; the supporting check uses those same regime grid bars with forecast above 0; the plan's 'too few cases' rule is reported as 'not observable' per the workflow.
- Size: unusual move +0.49 % (t 0.47, the cases of one day together: 219 days) per case over 10 bars, 0.007 of the coin's usual move (14.09 %); normal drift in its direction +1.66 %, total +2.15 %; 326 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.004 (not below 1), 142 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e2_calm-rise-big-day-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e2_calm-rise-big-day-continues_1d`
Measure: `measure.py`
