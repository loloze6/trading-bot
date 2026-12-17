---
plan: 133-03.b1.b2.b1_broken-low-after-rebound_1d
idea: 133-03.b1.b2.b1_broken-low-after-rebound
fit: adapted
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess short return over 10 bars: 0.0219741; t of the mean, cases clustered by day: 1.79437 (threshold: mean excess short return > 0 with t >= 2 to confirm; < 0 with t <= -2 to reject)
- Supporting check: upper-half minus lower-half |forecast| mean excess short return: -0.0118336, passed: False
- Counts: independent cases (days): 167, cases: 368
- Decided by: The t of the mean excess short return lies between -2 and 2.
- Reading: Situation recomputed as: swing lows (low equal to the minimum of the 5 bars around it) in the 90 bars before bar t, confirmed by bar t-1, counting those within 2 % of the nearest one at or above the close, >= 3, judged only on active bars whose 92-bar lookback lies inside the recorded window (all active bars by sign if none), expected side short; cases are grid bars (0, 10, ... of each window) with forecast < 0 and a close 10 bars later in the window; the coin's mean 10-bar return is over the same grids of all its windows; t clusters cases by UTC day with a D/(D-1) correction; halves of |forecast| are the top and bottom floor(n/2) cases after a stable sort (middle case dropped if odd); the plan's minimum of 30 days is applied as 'not observable'.
- Size: unusual move +1.66 % (t 2.19, the cases of one day together: 511 days) per case over 10 bars, 0.098 of the coin's usual move (16.98 %); normal drift in its direction -1.43 %, total +0.23 %; 697 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.794 (not below 1), 167 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-03.b1.b2.b1_broken-low-after-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b1.b2.b1_broken-low-after-rebound_1d`
Measure: `measure.py`
