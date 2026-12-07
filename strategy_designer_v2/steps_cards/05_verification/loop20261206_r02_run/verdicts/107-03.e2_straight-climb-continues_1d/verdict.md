---
plan: 107-03.e2_straight-climb-continues_1d
idea: 107-03.e2_straight-climb-continues
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3174 of 3174; 90 % needed).
Evidence:
- Main measure: mean 5-bar excess return, top third minus bottom third by er20 forecast: 0.0344555; Welch t: 2.9599 (threshold: confirm: difference > 0 with t >= 2 (and positive ratio coefficient); reject: difference < 0 with t <= -2)
- Supporting check: coefficient of raw ER20 in regression of excess 5-bar return on raw ER20 and 20-day return: 0.0498013, passed: True
- Counts: cases (rising-calm, non-overlapping 5-bar grid): 610, cases in top third: 203, cases in bottom third: 203, separate days in top third: 134, separate days in bottom third: 121, cases in supporting regression: 501
- Decided by: The top-minus-bottom difference is positive with t >= 2 and the ratio's supporting coefficient is positive.
- Reading: Cases are rising-calm bars at positions 0, 5, 10, ... of each window with a 5-bar return inside it, the coin's mean 5-bar return is taken on that grid over all its bars and windows, the thirds are the lowest and highest floor(n/3) cases by post_pipeline_value (ties ordered by time, then coin), the minimum of 30 cases and 20 separate days applies to each third, and the 20-day return is close[t]/close[t-20]-1 inside the window (cases without it are left out of the regression only).
- Size: unusual move +0.07 % (t 0.12, the cases of one day together: 388 days) per case over 5 bars, 0.004 of the coin's usual move (11.92 %); normal drift in its direction +0.86 %, total +0.94 %; 535 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.01169 on the check half (2022 onward) against +0.03446 on every window
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-03.e2_straight-climb-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-03.e2_straight-climb-continues_1d`
Measure: `measure.py`
