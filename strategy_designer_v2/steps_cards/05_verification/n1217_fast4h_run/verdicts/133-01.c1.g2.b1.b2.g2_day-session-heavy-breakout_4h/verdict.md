---
plan: 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h
idea: 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout
fit: adapted
status: confirmed
---
Situation check: 95 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 3-bar return per bet over the coin's normal 3-bar drift, before costs: 0.00465954; t of the mean, cases summed per day: 3.46746 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess 3-bar return on forecast at signal bar: 0.000867706, passed: True
- Counts: cases: 4783, distinct days: 1807
- Decided by: The mean excess return is positive with t >= 2 and the slope on forecast size is positive.
- Reading: A case is the first bet (forecast rise >= 2 points from its lowest level on its side since the last bet, from 0 after a flat) in each 3-bar grid cell counted from each window's first row; its day is the UTC date of the signal bar's timestamp; the t uses per-day summed deviations with a G/(G-1) correction; the plan's 'fewer gives inconclusive' minimum is reported as 'not observable' as the workflow requires.
- Size: unusual move +0.47 % (t 3.47, the cases of one day together: 1807 days) per case over 3 bars, 0.115 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.55 %; 4783 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0009453 on the check half (2022 onward) against +0.00466 on every window
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h`
Measure: `measure.py`
