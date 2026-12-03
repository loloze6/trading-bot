---
plan: 059-01.b1.b1.d1_choppy-calm-swing-scaled-rise_1d
idea: 059-01.b1.b1.d1_choppy-calm-swing-scaled-rise
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1096 of 1096; 90 % needed).
Evidence:
- Main measure: mean 14-bar unusual move of the long cases (return minus the coin's normal 14-bar drift): 0.0227153; t of the mean, cases of one day taken together: 1.41871 (threshold: confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: least-squares slope of the 14-bar unusual move on the forecast at the signal bar: -0.000280511, passed: False
- Counts: cases on distinct days: 170, cases: 242
- Decided by: The t lies between -2 and 2.
- Reading: A case is the first long bet (forecast rise of at least 2 points from its lowest long level since the last bet, from 0 after flat) in each 14-bar grid cell counted from each window's first row, dropped if its 14-bar return leaves the window; the normal drift is the coin's mean non-overlapping 14-bar return on the same grid over all its windows; the day-clustered t uses the G/(G-1) correction so it equals the ordinary t with one case per day.
- Size: unusual move +2.27 % (t 1.42, the cases of one day together: 170 days) per case over 14 bars, 0.112 of the coin's usual move (18.92 %); normal drift in its direction +2.25 %, total +4.53 %; 242 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.419 (not below 1), 170 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppyagitated_run/plans/059-01.b1.b1.d1_choppy-calm-swing-scaled-rise_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/backtests/059-01.b1.b1.d1_choppy-calm-swing-scaled-rise_1d`
Measure: `measure.py`
