---
plan: 114-01_month-end-volume-lifts-start_1d
idea: 114-01_month-end-volume-lifts-start
fit: exact
status: mismatch
---
Situation check: 76 % of the active bars are bars of the plan's situation on its side (90 % needed).
- Decided by: Only 76.2% of the 277 bars with a non-zero forecast are long on a month's last day with volume at or above its same-weekday 12-week usual, below the 90% needed.
- Reading: Month-end is the bar whose UTC date is the calendar month's last day, the situation needs the raw same-weekday volume ratio >= 1 (the veto's threshold) with a positive forecast; a case is a long bet (forecast rise >= 2 from its lowest level since the last bet, from 0 after flat) on a month-end bar, once per 3-bar grid cell; the t clusters cases by UTC day with a D/(D-1) correction; the upper half is forecast > median and the lower half forecast <= median; unmet minimum counts give 'not observable'.
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-01_month-end-volume-lifts-start_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-01_month-end-volume-lifts-start_1d`
Measure: `measure.py`
