---
plan: 123-01_lower-highs-run-weekly-fall_1d
idea: 123-01_lower-highs-run-weekly-fall
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1314 of 1314; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of 7-bar excess return (vs holding) on run of lower highs, falling agitated grid bars: 0.00179279; OLS slope t: 0.468245 (threshold: confirm: slope < 0 with t <= -2 (and supporting slope < 0); reject: slope > 0 with t >= +2)
- Supporting check: pooled OLS slope of excess return close[t+1]->close[t+7] on run length: 0.00335245, passed: False
- Counts: grid cases in the regime: 365, cases with a run of 2 or more: 101
- Decided by: The main t is between -2 and +2. No effect (common/verdicts.md): t in the idea's direction -0.468 (below 1), 101 cases (30 needed).
- Reading: Grid bars are positions 0, 7, 14, ... of each window whose regime_trend is falling and regime_agitation agitated and which have a close 7 bars ahead in the same window; the run is the recorded raw value, recomputed from the window's highs (capped at 30) where not recorded; holding is the coin's mean of the same return (7-bar, and close[t+1] to close[t+7] for the supporting check) over all grid bars of all its windows; the t is the ordinary least-squares t of the slope on the pooled cases.
- Size: unusual move -0.59 % (t -0.76, the cases of one day together: 225 days) per case over 7 bars, -0.044 of the coin's usual move (13.90 %); normal drift in its direction -0.81 %, total -1.39 %; 380 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.468 (below 1), 101 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/123-01_lower-highs-run-weekly-fall_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/123-01_lower-highs-run-weekly-fall_1d`
Measure: `measure.py`
