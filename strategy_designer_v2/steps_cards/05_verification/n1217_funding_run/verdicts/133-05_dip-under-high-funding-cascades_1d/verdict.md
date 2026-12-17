---
plan: 133-05_dip-under-high-funding-cascades_1d
idea: 133-05_dip-under-high-funding-cascades
fit: exact
status: mismatch
---
Situation check: 76 % of the active bars are bars of the plan's situation on its side (90 % needed).
- Decided by: Fewer than 90 percent of the bars with a nonzero forecast are short bars where the coin fell over the last day and funding sat above its 90-day mean (agreement 0.7575).
- Reading: Cases are short bets (forecast rise on the short side of at least 2 points), the first per 3-bar grid cell of each window, with a full 3-bar forward return in the window; drift is the coin's mean non-overlapping 3-bar return over all its windows; t clusters deviations by signal day with a D/(D-1) factor; the check compares cases strictly above vs strictly below the median |forecast|; the first bar of a window (no prior close) is not counted as in the situation; minimum counts not reached give not observable.
Plan: `steps_cards/03_test_plan/n1217_funding_run/plans/133-05_dip-under-high-funding-cascades_1d.md`
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-05_dip-under-high-funding-cascades_1d`
Measure: `measure.py`
