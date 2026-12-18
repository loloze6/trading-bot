---
plan: 134-01.g1.g1.g1.b1.b1.d3_quiet-coin-slide-continues_1d
idea: 134-01.g1.g1.g1.b1.b1.d3_quiet-coin-slide-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (112 of 112; 90 % needed).
Evidence:
- Main measure: OLS slope of short-side excess 10-bar return on absolute forecast: 0.00036991; slope t: 0.164341 (threshold: confirm if slope t >= 2 (with mean excess > 0); reject if slope t <= -2; at least 30 cases)
- Supporting check: mean short-side excess 10-bar return > 0: 0.0448148, passed: True
- Counts: cases: 85
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.164 (below 1), 85 cases (30 needed).
- Reading: Situation recomputed from closes inside each window (1-bar return over the 20-bar std, ddof 1, including the fall day, read 2 bars back, <= -2), active bars whose fall day lacks 20 returns of in-window history are left out of the agreement; a case is the first short bet (forecast falling at least 2 points below its least-negative level since the last bet, reset at 0 or a long) in each 10-bar grid cell of a window counted from its first row, its 10-bar return taken inside the window; the coin's mean 10-bar return is the mean over non-overlapping grid returns of all its windows pooled; the slope t is the OLS slope over its standard error.
- Size: unusual move +4.48 % (t 2.49, the cases of one day together: 48 days) per case over 10 bars, 0.300 of the coin's usual move (16.61 %); normal drift in its direction -0.57 %, total +3.91 %; 85 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.164 (below 1), 85 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d3_quiet-coin-slide-continues_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.g1.g1.b1.b1.d3_quiet-coin-slide-continues_1d`
Measure: `measure.py`
