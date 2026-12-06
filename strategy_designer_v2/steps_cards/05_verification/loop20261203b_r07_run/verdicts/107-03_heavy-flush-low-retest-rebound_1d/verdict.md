---
plan: 107-03_heavy-flush-low-retest-rebound_1d
idea: 107-03_heavy-flush-low-retest-rebound
fit: exact
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (28 of 28; 90 % needed).
Evidence:
- Main measure: mean excess 5-bar return of cases over the coin's mean 5-bar return: -0.012107; t of the mean, cases of one day taken together: -0.526279 (threshold: confirm: mean > 0 with t >= 2 and supporting check positive; reject: mean < 0 with t <= -2)
- Supporting check: mean excess above median forecast minus below median: 0.0472089, passed: True
- Counts: case-days: 21, cases: 22
- Decided by: The plan's minimum of 30 case-days is not reached (21 case-days).
- Reading: Situation rebuilt from prices: prior 30-day low = min of `low` over the 30 bars before t (earliest bar if tied), close within -2%..+2% of it and today's volume strictly below that day's, forecast > 0; the first 30 rows of each window (no prior 30 bars in the record) are left out of the check; a case is the first long bet (forecast rise >= 2 from its lowest positive level since the last bet, reset to 0 on a flat bar) in each 5-bar grid cell from each window's first row, with its return from the bet's close to 5 bars later inside the window; the day-clustered t uses a D/(D-1) correction; cases equal to the median forecast are left out of the split; fewer than 30 case-days gives 'not observable' as the minimum count.
- Size: unusual move -1.21 % (t -0.54, the cases of one day together: 21 days) per case over 5 bars, -0.085 of the coin's usual move (11.22 %); normal drift in its direction +0.70 %, total -0.52 %; 22 cases
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/107-03_heavy-flush-low-retest-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/107-03_heavy-flush-low-retest-rebound_1d`
Measure: `measure.py`
