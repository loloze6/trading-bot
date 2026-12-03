---
plan: 092-01.e1.e1.e1_long-run-pause-continues_4h
idea: 092-01.e1.e1.e1_long-run-pause-continues
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 18-bar unusual move after a long-run break: 0.00861296; t of the mean, cases of one day pooled: 3.04265 (threshold: positive with t >= 2 over at least 100 cases to confirm; negative with t <= -2 to reject)
- Supporting check: mean unusual move, runs >= 7 minus runs 5-6: 0.00417875, passed: True
- Counts: cases: 1687, days: 1049, cases with run >= 7: 373, cases with run 5-6: 1314
- Decided by: Mean unusual move positive with t >= 2 over at least 100 cases, and runs of 7+ beat runs of 5-6.
- Reading: A case is the first bar per 18-bar grid cell (from each window's first row) where the forecast rises from 0 to at least the 2-point band, with its 18-bar return inside the window; the situation's run length is last_history_value where recorded, else recomputed from closes; the supporting check fails if either run group has no case.
- Size: unusual move +0.86 % (t 3.04, the cases of one day together: 1049 days) per case over 18 bars, 0.082 of the coin's usual move (9.40 %); normal drift in its direction +0.72 %, total +1.58 %; 1687 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.006972 on the check half (2022 onward) against +0.008613 on every window
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1.e1_long-run-pause-continues_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/092-01.e1.e1.e1_long-run-pause-continues_4h`
Measure: `measure.py`
