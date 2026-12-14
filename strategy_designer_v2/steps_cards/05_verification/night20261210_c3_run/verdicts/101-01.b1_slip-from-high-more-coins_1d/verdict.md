---
plan: 101-01.b1_slip-from-high-more-coins_1d
idea: 101-01.b1_slip-from-high-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3342 of 3342; 90 % needed).
Evidence:
- Main measure: OLS slope of 20-day excess return on post_pipeline forecast, rising calm, 20-bar grid, day-clustered: 0.00307482; slope t (day-clustered): 1.31831 (threshold: confirm: slope > 0 with t >= 2 and supporting check > 0; reject: slope < 0 with t <= -2; else inconclusive; fewer than 30 grid cases: not observable)
- Supporting check: short book's mean excess gain (forecast/10 x excess 20-day return): 0.0103631, passed: True
- Counts: independent grid cases in the regime: 188, days: 77
- Decided by: The slope's t is between -2 and 2 (inconclusive rule).
- Reading: Cases are rising-calm bars (regime_trend 'rising', regime_agitation 'calm') at positions 0, 20, 40... of each window with a full 20-bar forward return; drift is the coin's mean 20-bar return on that grid over all its windows; rows with no recorded post_pipeline_value are left out; the slope's t uses day-clustered (CR1) standard errors; the supporting gain is taken as the short position's gain forecast/10 x excess return (the plan's words 'the short book's gain'), since -forecast/10 x excess would be the long side's gain.
- Size: unusual move -0.43 % (t -0.21, the cases of one day together: 159 days) per case over 20 bars, 0.003 of the coin's usual move (26.01 %); normal drift in its direction -3.40 %, total -3.83 %; 229 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.318 (not below 1), 188 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/101-01.b1_slip-from-high-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/101-01.b1_slip-from-high-more-coins_1d`
Measure: `measure.py`
