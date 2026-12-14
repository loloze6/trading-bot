---
plan: 056-01_choppy-agitation-depth-fall_1d
idea: 056-01_choppy-agitation-depth-fall
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (863 of 863; 90 % needed).
Evidence:
- Main measure: OLS slope of the excess 20-bar forward return on the forecast, choppy agitated grid bars: -0.000175495; slope t, day-clustered: -0.0493054 (threshold: slope t >= +2 (with supporting gain > 0) confirms; t <= -2 rejects; at least 30 independent cases)
- Supporting check: mean of -|forecast| x excess 20-bar return over the same cases: -0.0309047, passed: False
- Counts: independent in-regime cases (distinct days): 48, in-regime grid bars: 76
- Decided by: Slope t between -2 and +2: the plan's inconclusive rule. No effect (common/verdicts.md): t in the idea's direction -0.049 (below 1), 48 cases (30 needed).
- Reading: All choppy-agitated grid bars (positions 0,20,40,... of each window with a full 20-bar forward return) enter the regression including zero-forecast ones, the coin's mean 20-bar return is taken on the same grid over all its windows, same-day cases are combined via a day-clustered standard error, and independent cases are counted as distinct days.
- Size: unusual move +0.26 % (t 0.07, the cases of one day together: 50 days) per case over 20 bars, -0.025 of the coin's usual move (23.62 %); normal drift in its direction -3.74 %, total -3.48 %; 56 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.049 (below 1), 48 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/056-01_choppy-agitation-depth-fall_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/056-01_choppy-agitation-depth-fall_1d`
Measure: `measure.py`
