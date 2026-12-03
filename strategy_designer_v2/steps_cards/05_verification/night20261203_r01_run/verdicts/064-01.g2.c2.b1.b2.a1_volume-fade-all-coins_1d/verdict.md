---
plan: 064-01.g2.c2.b1.b2.a1_volume-fade-all-coins_1d
idea: 064-01.g2.c2.b1.b2.a1_volume-fade-all-coins
fit: exact
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1480 of 1480; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-direction 40-bar excess return: None (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess return on |forecast| > 0: None, passed: None
- Counts: cases: 31, distinct days: 15
- Decided by: the plan's minimum of 30 cases on at least 30 distinct days is not reached
- Reading: Cases are grid bars (positions 0, 40, 80... of each window with a full 40-bar return inside it) with forecast < 0, the drift is the coin's mean 40-bar grid return over all its windows, and the t is the weighted mean over its day-clustered standard error (weighted deviations summed per day, G/(G-1) correction); the plan's minimum counts are reported as not observable.
- Size: unusual move +5.44 % (t 1.05, the cases of one day together: 48 days) per case over 40 bars, 0.126 of the coin's usual move (31.37 %); normal drift in its direction -6.51 %, total -1.07 %; 54 cases
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c2.b1.b2.a1_volume-fade-all-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c2.b1.b2.a1_volume-fade-all-coins_1d`
Measure: `measure.py`
