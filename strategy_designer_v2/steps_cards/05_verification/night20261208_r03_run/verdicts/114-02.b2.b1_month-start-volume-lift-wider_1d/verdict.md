---
plan: 114-02.b2.b1_month-start-volume-lift-wider_1d
idea: 114-02.b2.b1_month-start-volume-lift-wider
fit: exact
status: mismatch
---
Situation check: 80 % of the active bars are bars of the plan's situation on its side (90 % needed).
- Decided by: Fewer than 90% of the bars with a non-zero forecast are long bars on a month's first day with same-weekday volume ratio >= 1, as the Fidelity's situation and side require.
- Reading: Cases are first-of-month bars (UTC date) with forecast >= 2 and a full 3-bar forward return inside their window; the coin's mean 3-bar return is taken on the non-overlapping grid (positions 0,3,6,...) of all its windows; the t of the weighted mean clusters by date (per-date sums of weight x deviation from the weighted mean, SE = sqrt(D/(D-1) * sum of squared date sums) / sum of weights); the correlation is Pearson over cases; the minimum counts are read on cases with a valid return, and fewer than the minimums gives 'not observable'.
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-02.b2.b1_month-start-volume-lift-wider_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.b2.b1_month-start-volume-lift-wider_1d`
Measure: `measure.py`
