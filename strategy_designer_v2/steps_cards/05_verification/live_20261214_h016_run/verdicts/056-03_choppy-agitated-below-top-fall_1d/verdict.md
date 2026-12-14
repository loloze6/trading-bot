---
plan: 056-03_choppy-agitated-below-top-fall_1d
idea: 056-03_choppy-agitated-below-top-fall
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1634 of 1634; 90 % needed).
Evidence:
- Main measure: slope of excess 20-bar return on forecast (day-clustered t): 0.00410899; day-clustered t of slope: 0.839084 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2)
- Supporting check: mean of minus excess 20-bar return > 0: -0.0137222, passed: False
- Counts: independent cases (days): 43, cases: 71
- Decided by: The slope's |t| is below 2. No effect (common/verdicts.md): t in the idea's direction +0.839 (below 1), 43 cases (30 needed).
- Reading: Regime bars are those with regime_trend 'choppy' and regime_agitation 'agitated'; the grid is positions 0,20,40,... of each window with a full 20-bar return inside the window; holding is the mean of all grid 20-bar returns of the coin over all its windows; the slope's t uses a day-clustered standard error (per-day summed scores, G/(G-1) correction); the plan's 'fewer than 30 independent days' minimum is reported as 'not observable'.
- Size: unusual move -0.42 % (t -0.16, the cases of one day together: 83 days) per case over 20 bars, -0.027 of the coin's usual move (24.94 %); normal drift in its direction -3.60 %, total -4.02 %; 94 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.839 (below 1), 43 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/056-03_choppy-agitated-below-top-fall_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/056-03_choppy-agitated-below-top-fall_1d`
Measure: `measure.py`
