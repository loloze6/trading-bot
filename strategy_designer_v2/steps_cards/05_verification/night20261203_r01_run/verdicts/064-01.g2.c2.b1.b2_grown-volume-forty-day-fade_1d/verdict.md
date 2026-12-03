---
plan: 064-01.g2.c2.b1.b2_grown-volume-forty-day-fade_1d
idea: 064-01.g2.c2.b1.b2_grown-volume-forty-day-fade
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1480 of 1480; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-direction excess 40-bar return: 0.231618; t of weighted mean, day-clustered: 3.57425 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of short-direction excess 40-bar return on |forecast|: -0.000779867, passed: False
- Counts: cases: 31, distinct days: 15
- Decided by: Minimum count not reached: 31 cases (minimum 30) on 15 distinct days (minimum 20).
- Reading: Cases are grid bars 0,40,80,... of each window with forecast < 0 and a close 40 bars later in the same window; drift is the coin's mean 40-bar return on those grids over all its windows; the weighted mean's t uses the weighted deviations w*(x-mean) summed per UTC day (clustered SE with nd/(nd-1)); the plan's 'fewer than 30 cases or 20 days' rule is reported as not observable.
- Size: unusual move +5.44 % (t 1.05, the cases of one day together: 48 days) per case over 40 bars, 0.126 of the coin's usual move (31.37 %); normal drift in its direction -6.51 %, total -1.07 %; 54 cases
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c2.b1.b2_grown-volume-forty-day-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c2.b1.b2_grown-volume-forty-day-fade_1d`
Measure: `measure.py`
