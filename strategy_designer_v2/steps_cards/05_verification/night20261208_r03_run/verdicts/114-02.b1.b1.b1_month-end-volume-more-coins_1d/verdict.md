---
plan: 114-02.b1.b1.b1_month-end-volume-more-coins_1d
idea: 114-02.b1.b1.b1_month-end-volume-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of 4-bar excess return on forecast, month-end cases: 0.00115458; slope t, cases summed by date (cluster-robust): 1.08313 (threshold: confirm: t >= 2 with forecast-weighted mean excess > 0; reject: t <= -2)
- Supporting check: forecast-weighted mean excess 4-bar return: 0.00671837, passed: True
- Counts: cases: 693, distinct month-end dates: 93
- Decided by: Inconclusive: the slope's t is between -2 and 2.
- Reading: A case is every month-end bar (the bar's UTC date is the last day of its calendar month) with forecast > 0 and a close 4 rows later in the same window; the drift is the coin's mean 4-bar return on the non-overlapping grid (rows 0,4,8,...) of all its windows pooled; the slope is OLS of excess return on forecast with a cluster-robust standard error that sums the cases' score terms per month-end date (G/(G-1) correction); the plan's 'at least 200 cases on 40 dates' minimum is reported as 'not observable'.
- Size: unusual move +0.32 % (t 0.30, the cases of one day together: 86 days) per case over 4 bars, 0.033 of the coin's usual move (10.56 %); normal drift in its direction +0.50 %, total +0.82 %; 496 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.083 (not below 1), 693 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-02.b1.b1.b1_month-end-volume-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.b1.b1.b1_month-end-volume-more-coins_1d`
Measure: `measure.py`
