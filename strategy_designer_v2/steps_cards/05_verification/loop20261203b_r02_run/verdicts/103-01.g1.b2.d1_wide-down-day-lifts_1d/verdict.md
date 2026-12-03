---
plan: 103-01.g1.b2.d1_wide-down-day-lifts_1d
idea: 103-01.g1.b2.d1_wide-down-day-lifts
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1348 of 1348; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 3-day return on forecast (forecast > 0, non-overlapping 3-bar grid): 0.00110294; slope t, cases of the same day clustered: 1.20165 (threshold: confirm if t >= 2 (with weighted mean excess > 0); reject if t <= -2; at least 30 distinct days)
- Supporting check: forecast-weighted mean excess 3-day return > 0: 0.000676035, passed: True
- Counts: distinct days with a case: 251, cases: 432
- Decided by: The slope's t lies between -2 and 2.
- Reading: Situation = bar closing below the prior close with the range multiple recorded, side long (forecast > 0); active bars on a window's first row are left out of the check since their prior close is not in the window; cases are all grid bars with forecast > 0 (no extra regime filter, as the criterion states); the coin's mean 3-bar return is taken over the non-overlapping grid of all its windows; the slope's t uses cluster-robust (by UTC day) standard errors with the G/(G-1) correction.
- Size: unusual move +0.14 % (t 0.34, the cases of one day together: 476 days) per case over 3 bars, 0.012 of the coin's usual move (8.36 %); normal drift in its direction +0.31 %, total +0.45 %; 758 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.202 (not below 1), 251 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-01.g1.b2.d1_wide-down-day-lifts_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-01.g1.b2.d1_wide-down-day-lifts_1d`
Measure: `measure.py`
