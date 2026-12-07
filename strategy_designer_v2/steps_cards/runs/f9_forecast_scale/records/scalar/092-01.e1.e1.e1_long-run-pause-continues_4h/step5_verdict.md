---
plan: 092-01.e1.e1.e1_long-run-pause-continues_4h
idea: 092-01.e1.e1.e1_long-run-pause-continues
fit: adapted
status: confirmed
---
Situation check: 98 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 18-bar unusual move after a long-run break: 0.00804901; t of the mean, cases of one day pooled: 3.24694 (threshold: positive with t >= 2 over at least 100 cases to confirm; negative with t <= -2 to reject)
- Supporting check: mean unusual move, runs >= 7 minus runs 5-6: 0.00663182, passed: True
- Counts: cases: 3842, days: 1556, cases with run >= 7: 797, cases with run 5-6: 3045
- Decided by: Mean unusual move positive with t >= 2 over at least 100 cases, and runs of 7+ beat runs of 5-6.
- Reading: A case is the first bar per 18-bar grid cell (from each window's first row) where the forecast rises from 0 to at least the 2-point band, with its 18-bar return inside the window; the situation's run length is last_history_value where recorded, else recomputed from closes; the supporting check fails if either run group has no case.
- Size: unusual move +0.80 % (t 3.25, the cases of one day together: 1556 days) per case over 18 bars, 0.078 of the coin's usual move (9.29 %); normal drift in its direction +0.52 %, total +1.32 %; 3842 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/../../../../../tmp/f9/scalar/steps/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
Record: `steps_cards/../../../../../tmp/f9/scalar/steps/04_backtest/night11_riserun_run/common/backtests/092-01.e1.e1.e1_long-run-pause-continues_4h`
Measure: `measure.py`
