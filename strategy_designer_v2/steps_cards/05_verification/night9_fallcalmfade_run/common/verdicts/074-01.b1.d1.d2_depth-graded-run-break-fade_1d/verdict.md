---
plan: 074-01.b1.d1.d2_depth-graded-run-break-fade_1d
idea: 074-01.b1.d1.d2_depth-graded-run-break-fade
fit: adapted
status: confirmed
---
Situation check: 98 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean next-bar return minus coin mean, short direction, on forecast < 0: 0.00423452; t of the mean, cases summed per day: 2.0881 (threshold: confirm: mean > 0 with t >= 2 and check passes; reject: t <= -2)
- Supporting check: excess return top half minus bottom half of |forecast|: 0.00704543, passed: True
- Counts: independent case-days: 843, cases: 3172, active bars: 3183
- Decided by: Mean short-direction excess return > 0 with t >= 2 and the top-half minus bottom-half difference > 0.
- Reading: Profile is the 60-bar close change in percent below -10 and the down-run is counted from closes inside the window, falling back to the recorded regime where the window lacks the history; t clusters cases by UTC day (deviations summed per day); top half of |forecast| is cases above the median |forecast|, bottom half at or below; fewer than 30 case-days is reported as not observable.
- Size: unusual move +0.42 % (t 2.05, the cases of one day together: 837 days) per case over 1 bars, 0.080 of the coin's usual move (5.44 %); normal drift in its direction -0.12 %, total +0.30 %; 3156 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d1.d2_depth-graded-run-break-fade_1d.md`
Record: `steps_cards/04_backtest/night9_fallcalmfade_run/common/backtests/074-01.b1.d1.d2_depth-graded-run-break-fade_1d`
Measure: `measure.py`
