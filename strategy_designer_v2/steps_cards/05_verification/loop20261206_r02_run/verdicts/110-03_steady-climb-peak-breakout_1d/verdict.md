---
plan: 110-03_steady-climb-peak-breakout_1d
idea: 110-03_steady-climb-peak-breakout
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (27 of 27; 90 % needed).
Evidence:
- Main measure: mean unusual 20-bar move after break bets: 0.135957; t of the mean, cases of one day taken together: 2.3652 (threshold: confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move above-median forecast minus below-median: 0.0574546, passed: True
- Counts: cases: 22, cases on distinct days: 22
- Decided by: Fewer than 30 cases on distinct days (22), so the data cannot show the idea.
- Reading: Break bars are computed from closes inside each window only, so active bars with fewer than 80 prior bars in their window are left out of the agreement share; a case is a rise of the forecast of 2 or more on the long side, kept once per 20-bar grid cell of its window and only when its 20-bar return ends inside the window; the drift is the coin's mean 20-bar return on the non-overlapping grid of all its windows; cases at the median forecast are left out of the supporting check; the plan's 'fewer than 30 cases on distinct days' is applied as the minimum count (not observable).
- Size: unusual move +13.60 % (t 2.42, the cases of one day together: 22 days) per case over 20 bars, 0.606 of the coin's usual move (24.68 %); normal drift in its direction +3.24 %, total +16.84 %; 22 cases
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/110-03_steady-climb-peak-breakout_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-03_steady-climb-peak-breakout_1d`
Measure: `measure.py`
