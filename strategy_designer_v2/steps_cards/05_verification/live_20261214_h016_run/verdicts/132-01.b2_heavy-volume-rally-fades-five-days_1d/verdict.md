---
plan: 132-01.b2_heavy-volume-rally-fades-five-days_1d
idea: 132-01.b2_heavy-volume-rally-fades-five-days
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (56 of 56; 90 % needed).
Evidence:
- Main measure: mean short-direction 5-day return beyond the coin's drift on cases (forecast <= -2, once per 5-bar cell): 0.0214443; t of the mean, cases summed per day: 1.31644 (threshold: t >= 2 (short direction) confirms with heavy-minus-light > 0; t <= -2 rejects; otherwise inconclusive)
- Supporting check: heavy-minus-light mean short-direction unusual move (split at median volume ratio): 0.0148804, passed: True
- Counts: distinct case days: 45, cases: 51
- Decided by: The main t lies between -2 and 2.
- Reading: The situation was recomputed from closes as the 1-day return over the standard deviation (ddof 1) of the last 20 one-day returns including the bar, situation when >= 2 with a short forecast; active bars whose first 20 bars of window leave it uncomputable are left out of the agreement; a case is the first bar of each 5-bar grid cell (from each window's first row) with forecast <= -2 and a full 5-bar return inside its window, the drift is the coin's mean 5-bar return on that grid over all its windows, the t is on per-day sums of the cases' deviations, the heavy half is above the median volume ratio and the light half at or below it (ratio recomputed from volumes where unrecorded), and the plan's 'fewer than 30 distinct case days' is treated as a minimum count, so it gives 'not observable'.
- Size: unusual move +2.14 % (t 1.36, the cases of one day together: 45 days) per case over 5 bars, 0.176 of the coin's usual move (11.73 %); normal drift in its direction -0.85 %, total +1.30 %; 51 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.316 (not below 1), 45 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/132-01.b2_heavy-volume-rally-fades-five-days_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/132-01.b2_heavy-volume-rally-fades-five-days_1d`
Measure: `measure.py`
