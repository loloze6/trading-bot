---
plan: 107-02_retest-volume-below-average-rebound_1d
idea: 107-02_retest-volume-below-average-rebound
fit: exact
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (9 of 9; 90 % needed).
Evidence:
- Main measure: mean excess 5-day return of bets over coin's mean 5-day return: -0.02817; t of the mean, clustered by day: -1.27407 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean excess above-median forecast minus below-median: 0.00779955, passed: True
- Counts: cases: 6, distinct days: 6
- Decided by: The plan's minimum of 20 cases on at least 20 distinct days is not reached.
- Reading: Situation recomputed per window from prices (close within -2%..+2% of the lowest low of the prior 30 bars, that low's bar's volume >= 1.5x the mean of the 20 bars before it, first occurrence on ties), active bars lacking that in-window history left out of the agreement; cases are long bets (forecast rise >= 2 from its lowest positive level since the last bet, reset at 0), the first per 5-bar grid cell of each window, with no extra regime filter; the t clusters deviations summed per UTC day with a D/(D-1) correction; cases at the median forecast are left out of the supporting check; the plan's 'fewer than 20 cases (on at least 20 distinct days)' is read as a minimum count, so below it the status is not observable.
- Size: unusual move -2.82 % (t -1.40, the cases of one day together: 6 days) per case over 5 bars, -0.270 of the coin's usual move (11.22 %); normal drift in its direction +0.69 %, total -2.13 %; 6 cases
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/107-02_retest-volume-below-average-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/107-02_retest-volume-below-average-rebound_1d`
Measure: `measure.py`
