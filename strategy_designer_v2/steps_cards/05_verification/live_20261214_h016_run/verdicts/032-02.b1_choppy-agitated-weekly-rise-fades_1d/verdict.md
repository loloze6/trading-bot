---
plan: 032-02.b1_choppy-agitated-weekly-rise-fades_1d
idea: 032-02.b1_choppy-agitated-weekly-rise-fades
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (813 of 813; 90 % needed).
Evidence:
- Main measure: t of the OLS slope of excess 7-bar return on forecast (in-regime grid cells, forecast < 0): -1.56583; OLS slope t: -1.56583 (threshold: confirm if t >= 2 and supporting check passes; reject if t <= -2; else inconclusive; fewer than 30 cells: not observable)
- Supporting check: mean excess 7-bar return in the short's direction > 0: -0.00655627, passed: False
- Counts: cells: 117
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.566 (below 1), 117 cases (30 needed).
- Reading: Cells are rows at positions 0, 7, 14, ... of each window with regime_trend 'choppy' and regime_agitation 'agitated' and forecast < 0 and a 7-bar forward return inside the window; the drift is the coin's mean non-overlapping 7-bar return over all its windows; the slope's t is the OLS slope over its standard error; the plan's minimum of 30 cells is applied as 'not observable'.
- Size: unusual move +0.14 % (t 0.13, the cases of one day together: 137 days) per case over 7 bars, 0.020 of the coin's usual move (13.78 %); normal drift in its direction -1.14 %, total -1.00 %; 169 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.566 (below 1), 117 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/032-02.b1_choppy-agitated-weekly-rise-fades_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/032-02.b1_choppy-agitated-weekly-rise-fades_1d`
Measure: `measure.py`
