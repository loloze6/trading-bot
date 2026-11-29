---
plan: 092-01.e1.e2.e1_up-bar-count-continuation_4h
idea: 092-01.e1.e2.e1_up-bar-count-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 18-bar move of long cases: 0.00543934; t with cases pooled by day: 2.58953 (threshold: confirm: mean > 0 with t >= 2 and correlation > 0; reject: mean < 0 with t <= -2)
- Supporting check: correlation of up_run_len with unusual move: 0.0456912, passed: True
- Counts: distinct case-days: 1706, cases: 3325
- Decided by: Mean unusual move above 0 with t >= 2 and a positive run-length correlation: the confirm rule.
- Reading: Cases are the first long bet (forecast rise >= 2 from its low since the last bet) in each 18-bar grid cell of a window, cases without 18 bars left in the window are dropped, the normal drift is the coin's mean non-overlapping 18-bar return over all its windows, and the day-pooled t uses summed daily deviations with a G/(G-1) correction.
- Size: unusual move +0.54 % (t 2.59, the cases of one day together: 1706 days) per case over 18 bars, 0.056 of the coin's usual move (9.40 %); normal drift in its direction +0.73 %, total +1.27 %; 3325 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.006894 on the check half (2022 onward) against +0.005439 on every window
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e2.e1_up-bar-count-continuation_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/092-01.e1.e2.e1_up-bar-count-continuation_4h`
Measure: `measure.py`
