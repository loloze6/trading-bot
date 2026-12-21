---
plan: 136-02_heavy-volume-breakout-continuation_4h
idea: 136-02_heavy-volume-breakout-continuation
fit: adapted
status: confirmed
---
Situation check: 97 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 3-bar return per case: 0.00244412; t of the mean, cases summed per day: 3.49989 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: upper-half minus lower-half mean excess return (median forecast split): 0.00429831, passed: True
- Counts: cases: 14635, upper half cases: 7318, lower half cases: 7317, days: 2871
- Decided by: The mean excess 3-bar return is positive with t >= 2 and the heavier half's mean excess return is above the lighter half's.
- Reading: Situation computed per window as close > max of the 6 prior highs and volume > mean of the 30 prior volumes (recorded heavy_volume raw value > 0 used where present), long side, active bars without enough history counted as not agreeing; a case is the first bet (rise of >= 2 forecast points from its lowest long level since the last bet) in each 3-bar grid cell from each window's first row, with a full 3-bar return inside the window; the coin's mean 3-bar return is taken on the same non-overlapping grid over all its windows; t clusters deviations by UTC day of the signal bar; halves are split by forecast rank (lower floor(n/2) cases vs the rest, ties by time order).
- Size: unusual move +0.24 % (t 3.50, the cases of one day together: 2871 days) per case over 3 bars, 0.062 of the coin's usual move (3.83 %); normal drift in its direction +0.09 %, total +0.33 %; 14635 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/136-02_heavy-volume-breakout-continuation_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/common/backtests/136-02_heavy-volume-breakout-continuation_4h`
Measure: `measure.py`
