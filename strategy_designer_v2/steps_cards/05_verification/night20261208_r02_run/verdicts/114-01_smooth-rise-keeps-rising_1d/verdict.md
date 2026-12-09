---
plan: 114-01_smooth-rise-keeps-rising_1d
idea: 114-01_smooth-rise-keeps-rising
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next-14-bar excess return on forecast, pooled: 0.0015674; slope t, cases summed per day: 1.76578 (threshold: t >= 2 to confirm (with ordinary-day slope > 0); t <= -2 to reject)
- Supporting check: slope on grid cases with |forecast| below its median: 0.00319156, passed: True
- Counts: grid cases: 2152, days: 271, ordinary-day cases: 1076, active bars: 32729
- Decided by: The main slope's t is between -2 and 2.
- Reading: Active bars are bars with a non-zero forecast and a raw value that is recorded or can be recomputed inside the window; the main slope's t is the date-clustered (summed per day) sandwich t with a G/(G-1) correction; the supporting check uses grid cases with |forecast| strictly below the median; the 300-grid-case minimum maps to 'not observable'.
- Size: unusual move +2.02 % (t 2.81, the cases of one day together: 1002 days) per case over 14 bars, 0.080 of the coin's usual move (20.26 %); normal drift in its direction -0.03 %, total +1.99 %; 1937 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.766 (not below 1), 1076 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-01_smooth-rise-keeps-rising_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01_smooth-rise-keeps-rising_1d`
Measure: `measure.py`
