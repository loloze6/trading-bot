---
plan: 110-02_recovery-completeness-graded-rise_1d
idea: 110-02_recovery-completeness-graded-rise
fit: adapted
status: mismatch
---
Situation check: 62 % of the active bars are bars of the plan's situation on its side (90 % needed).
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (50 of 50; 90 % needed).
- Decided by: Fewer than 90 % of the bars with a non-zero forecast are long bars of the plan's situation (close-low within the last 4 of 8 closes and an 8-day range of at least 4.5 usual daily moves).
- Reading: Situation recomputed per window from closes (bars since the 8-close low <= 3 i.e. BarsSinceLow 8-bars >= 5; 8-close range / mean |daily close change| over 30 bars >= 4.5), bars without that history left out of the check; a case is the first bet (forecast rise >= 2 from its lowest positive level since the last bet, from 0 after flat) in each 5-bar grid cell from each window's first row, the coin's mean 5-bar return is taken on that grid over all its windows, the day-clustered t sums deviations per UTC day with a G/(G-1) correction, and the median split puts forecasts above the median in the upper half and the rest in the lower half.
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/110-02_recovery-completeness-graded-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/110-02_recovery-completeness-graded-rise_1d`
Measure: `measure.py`
