---
plan: 103-04_wide-day-low-close-rise_1d
idea: 103-04_wide-day-low-close-rise
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (473 of 473; 90 % needed).
Evidence:
- Main measure: mean unusual 5-bar move per case (return minus coin's normal 5-bar drift): -0.00770771; t of the mean, cases of one day taken together: -0.808332 (threshold: confirm: mean > 0 with day-clustered t >= 2 over >= 30 cases; reject: mean < 0 with t <= -2 over >= 30 cases)
- Supporting check: mean unusual move, upper-half forecast minus lower-half forecast: -0.00489932, passed: False
- Counts: cases: 258, distinct days: 173
- Decided by: Inconclusive rule: t between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.808 (below 1), 258 cases (30 needed).
- Reading: Situation recomputed from prices as close location (close-low)/(high-low) < 0.5 with a positive forecast (zero-range bars count as outside it); cases are bets (forecast rise >= 2 points from its lowest long level since the last bet, reset at 0 after a flat) taking the first bet in each 5-bar grid cell from each window's first row, dropping cases without 5 bars left in the window; the median split puts cases with forecast above the median in the upper half and the rest in the lower half; the minimums are read as both 30 cases and 20 distinct days, either one unmet making it not observable.
- Size: unusual move -0.77 % (t -0.81, the cases of one day together: 173 days) per case over 5 bars, -0.077 of the coin's usual move (11.22 %); normal drift in its direction +0.57 %, total -0.20 %; 258 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.808 (below 1), 258 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-04_wide-day-low-close-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-04_wide-day-low-close-rise_1d`
Measure: `measure.py`
