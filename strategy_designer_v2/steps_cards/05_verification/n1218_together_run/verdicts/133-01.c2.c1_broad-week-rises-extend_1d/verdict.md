---
plan: 133-01.c2.c1_broad-week-rises-extend_1d
idea: 133-01.c2.c1_broad-week-rises-extend
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 10-bar excess return of in-regime cases over holding the coin: 0.00401178; t of the mean, cases of one day summed: 0.297308 (threshold: confirm: mean > 0 with t >= 2 (and supporting check > 0); reject: mean < 0 with t <= -2)
- Supporting check: mean excess above median forecast minus below median: 0.0358673, passed: True
- Counts: cases: 881, distinct days: 131
- Decided by: The t of the mean excess return lies between -2 and 2: inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.297 (below 1), 881 cases (30 needed).
- Reading: Coin 5-bar return recomputed from closes inside each window (first 5 bars of a window, where it cannot be computed, left out of the check), breadth taken as recorded centred share + 0.5 or recomputed from other closes; cases are grid bars (positions 0,10,20,...) with forecast > 0 and a full 10-bar forward return in the window; the coin's mean is over all its grid returns in all windows; cases equal to the median forecast are in neither half; t uses per-day summed deviations with a D/(D-1) correction; below the minimum counts the status is 'not observable'.
- Size: unusual move -0.43 % (t -0.51, the cases of one day together: 411 days) per case over 10 bars, -0.025 of the coin's usual move (16.73 %); normal drift in its direction +1.27 %, total +0.85 %; 2050 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.297 (below 1), 881 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-01.c2.c1_broad-week-rises-extend_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-01.c2.c1_broad-week-rises-extend_1d`
Measure: `measure.py`
