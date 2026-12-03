---
plan: 103-03_range-burst-after-quiet-rise_1d
idea: 103-03_range-burst-after-quiet-rise
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1186 of 1186; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar excess return (vs holding) on forecast, in-regime grid bars: 0.000661035; slope t, cases of one day summed (day-clustered): 0.96532 (threshold: t >= 2 with supporting check passing confirms; t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean 5-bar excess return on grid bars with forecast > 0: -0.00165167, passed: False
- Counts: in-regime grid bars: 537, grid bars with forecast > 0: 243, days of in-regime grid bars: 257
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.965 (below 1), 243 cases (30 needed).
- Reading: In-regime means regime_trend 'choppy' and regime_agitation 'calm' on the grid bar; grid bars without a 5-bar forward return inside their window are left out of the measure and the counts; holding is the coin's mean 5-bar return on the non-overlapping grid of all its windows; the slope's t uses a day-clustered standard error (score deviations summed per calendar day, G/(G-1) correction); the plan's minimum counts (100 grid bars, 30 with forecast > 0) are applied as 'not observable'.
- Size: unusual move -0.26 % (t -0.48, the cases of one day together: 361 days) per case over 5 bars, -0.030 of the coin's usual move (11.34 %); normal drift in its direction +0.52 %, total +0.26 %; 507 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.965 (below 1), 243 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-03_range-burst-after-quiet-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-03_range-burst-after-quiet-rise_1d`
Measure: `measure.py`
