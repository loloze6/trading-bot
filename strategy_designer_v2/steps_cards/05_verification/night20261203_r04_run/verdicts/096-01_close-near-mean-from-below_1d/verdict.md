---
plan: 096-01_close-near-mean-from-below_1d
idea: 096-01_close-near-mean-from-below
fit: exact
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (5887 of 5887; 90 % needed).
Evidence:
- Main measure: mean 5-bar forward return, stronger half minus weaker half (split at median |forecast|): None (threshold: confirm: Welch t <= -2 with supporting check passing; reject: Welch t >= +2)
- Supporting check: none
- Counts: grid cases: 1146, stronger half cases: 0, weaker half cases: 1146, coins: 12
- Decided by: The plan's minimum counts are not reached: 0 stronger-half cases < 30.
- Reading: Grid positions 0,5,10,... from each window's first row, cases need close[t+5] inside the window; the stronger half is |forecast| strictly above the median and the weaker half at or below it; the coin's normal drift is its mean non-overlapping 5-bar return over all its windows, subtracted per case before averaging the stronger half; a coin counts toward the 3-coin minimum if it has at least one case; the plan's minimum counts, when not reached, give 'not observable'.
- Size: unusual move +1.65 % (t 1.15, the cases of one day together: 92 days) per case over 5 bars, 0.146 of the coin's usual move (11.22 %); normal drift in its direction -0.34 %, total +1.31 %; 140 cases
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/096-01_close-near-mean-from-below_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/096-01_close-near-mean-from-below_1d`
Measure: `measure.py`
