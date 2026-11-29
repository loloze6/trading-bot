---
plan: 092-01.e1.e2.e1_up-bar-count-continuation_4h
idea: 092-01.e1.e2.e1_up-bar-count-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 18-bar move of long cases: 0.00554004; t with cases pooled by day: 2.62021 (threshold: confirm: mean > 0 with t >= 2 and correlation > 0; reject: mean < 0 with t <= -2)
- Supporting check: correlation of up_run_len with unusual move: 0.0312078, passed: True
- Counts: distinct case-days: 1927, cases: 4666
- Decided by: Mean unusual move above 0 with t >= 2 and a positive run-length correlation: the confirm rule.
- Reading: Cases are the first long bet (forecast rise >= 2 from its low since the last bet) in each 18-bar grid cell of a window, cases without 18 bars left in the window are dropped, the normal drift is the coin's mean non-overlapping 18-bar return over all its windows, and the day-pooled t uses summed daily deviations with a G/(G-1) correction.
- Size: unusual move +0.55 % (t 2.62, the cases of one day together: 1927 days) per case over 18 bars, 0.057 of the coin's usual move (9.37 %); normal drift in its direction +0.67 %, total +1.23 %; 4666 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e2.e1_up-bar-count-continuation_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/common/backtests/092-01.e1.e2.e1_up-bar-count-continuation_4h`
Measure: `measure.py`
