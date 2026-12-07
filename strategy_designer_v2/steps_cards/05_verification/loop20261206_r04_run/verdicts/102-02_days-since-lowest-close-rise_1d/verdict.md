---
plan: 102-02_days-since-lowest-close-rise_1d
idea: 102-02_days-since-lowest-close-rise
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2733 of 2733; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-bar forward return on forecast: -0.000646916; OLS slope t: -3.81823e-16 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: grid cases inside the regime: 526
- Decided by: Inconclusive rule: t = -0.00 lies between -2 and 2 over 526 cases. No effect (common/verdicts.md): t in the idea's direction -0.000 (below 1), 526 cases (30 needed).
- Reading: A case is a falling-agitated bar (record's regime columns) at positions 0, 5, 10, ... of each window with close[t+5] in the same window; the regressor is the record's forecast at that bar; the coin's mean 5-bar return is taken on the same non-overlapping grid over all its windows; the t is the ordinary OLS slope t.
- Size: unusual move -0.65 % (t -0.54, the cases of one day together: 60 days) per case over 5 bars, -0.057 of the coin's usual move (11.92 %); normal drift in its direction +0.63 %, total -0.02 %; 85 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.000 (below 1), 526 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/102-02_days-since-lowest-close-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/102-02_days-since-lowest-close-rise_1d`
Measure: `measure.py`
