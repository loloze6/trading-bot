---
plan: 059-01.b1.b1.d1.b1.b1.d3_choppy-calm-confirmed-rise-continues_1d
idea: 059-01.b1.b1.d1.b1.b1.d3_choppy-calm-confirmed-rise-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2228 of 2228; 90 % needed).
Evidence:
- Main measure: slope of excess 7-bar forward return on forecast (pooled, grid cases with forecast > 0): 0.0013978; OLS slope t: 1.06892 (threshold: confirm if t >= 2 with mean excess return > 0; reject if t <= -2; at least 100 independent grid cases)
- Supporting check: mean excess 7-bar forward return over the same cases > 0: 0.00265108, passed: True
- Counts: independent grid cases: 292
- Decided by: Slope t is between -2 and 2 (the plan's inconclusive rule).
- Reading: Situation = recorded signal_rise raw value > 0 (recomputed from closes inside the window when not recorded; active bars where it cannot be known are left out) with a long forecast; the coin's mean 7-bar return is the mean of its non-overlapping grid returns over all its windows; cases are grid bars (positions 0,7,14,... of each window) with forecast > 0 and a 7-bar forward return inside the window; the slope t is the OLS t of excess return on forecast, pooled across coins; fewer than 100 cases gives 'not observable'.
- Size: unusual move +0.52 % (t 0.68, the cases of one day together: 285 days) per case over 7 bars, 0.027 of the coin's usual move (12.93 %); normal drift in its direction +0.95 %, total +1.47 %; 435 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.069 (not below 1), 292 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppyagitated_run/plans/059-01.b1.b1.d1.b1.b1.d3_choppy-calm-confirmed-rise-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/backtests/059-01.b1.b1.d1.b1.b1.d3_choppy-calm-confirmed-rise-continues_1d`
Measure: `measure.py`
