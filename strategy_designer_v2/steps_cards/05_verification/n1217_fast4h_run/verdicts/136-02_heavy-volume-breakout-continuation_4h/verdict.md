---
plan: 136-02_heavy-volume-breakout-continuation_4h
idea: 136-02_heavy-volume-breakout-continuation
fit: adapted
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 3-bar return per case: 0.00302554; t of the mean, cases summed per day: 3.48472 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: upper-half minus lower-half mean excess return (median forecast split): 0.00526854, passed: True
- Counts: cases: 8524, upper half cases: 4262, lower half cases: 4262, days: 2472
- Decided by: The mean excess 3-bar return is positive with t >= 2 and the heavier half's mean excess return is above the lighter half's.
- Reading: Situation computed per window as close > max of the 6 prior highs and volume > mean of the 30 prior volumes (recorded heavy_volume raw value > 0 used where present), long side, active bars without enough history counted as not agreeing; a case is the first bet (rise of >= 2 forecast points from its lowest long level since the last bet) in each 3-bar grid cell from each window's first row, with a full 3-bar return inside the window; the coin's mean 3-bar return is taken on the same non-overlapping grid over all its windows; t clusters deviations by UTC day of the signal bar; halves are split by forecast rank (lower floor(n/2) cases vs the rest, ties by time order).
- Size: unusual move +0.30 % (t 3.49, the cases of one day together: 2472 days) per case over 3 bars, 0.075 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.39 %; 8524 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.001443 on the check half (2022 onward) against +0.003026 on every window
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/136-02_heavy-volume-breakout-continuation_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/136-02_heavy-volume-breakout-continuation_4h`
Measure: `measure.py`
