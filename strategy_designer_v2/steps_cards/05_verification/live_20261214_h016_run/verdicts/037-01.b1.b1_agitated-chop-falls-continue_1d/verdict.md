---
plan: 037-01.b1.b1_agitated-chop-falls-continue_1d
idea: 037-01.b1.b1_agitated-chop-falls-continue
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (670 of 670; 90 % needed).
Evidence:
- Main measure: slope of excess 10-day return on the forecast (grid bars with forecast < 0): -0.00144114; OLS slope t: -0.376641 (threshold: confirm: slope t >= 2 with the supporting check passing and at least 30 cases; reject: slope t <= -2 or short-direction mean excess return t <= -2)
- Supporting check: mean short-direction excess 10-day return > 0: -0.0034364, passed: False
- Counts: cases: 61
- Decided by: slope t between -2 and 2 and no reject rule met. No effect (common/verdicts.md): t in the idea's direction -0.377 (below 1), 61 cases (30 needed).
- Reading: the situation is a 20-day return below 0 (recomputed as close[t]/close[t-20]-1 inside the window) and a negative raw fall5_swings value, on the short side; active bars in a window's first 20 rows, where the 20-day return cannot be computed (40 bars), are left out of the agreement; the coin's mean 10-day return is the mean of its non-overlapping grid returns over all its windows, the slope t is the OLS slope over its standard error with an intercept, and the short mean's t is the ordinary t of the mean.
- Size: unusual move -0.46 % (t -0.27, the cases of one day together: 107 days) per case over 10 bars, -0.028 of the coin's usual move (16.59 %); normal drift in its direction -1.36 %, total -1.82 %; 133 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.377 (below 1), 61 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/037-01.b1.b1_agitated-chop-falls-continue_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/037-01.b1.b1_agitated-chop-falls-continue_1d`
Measure: `measure.py`
