---
plan: 033-01_scaled-daily-fall-next-day-rebound_1d
idea: 033-01_scaled-daily-fall-next-day-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next-day return minus drift against forecast, on forecast > 0: 0.000298394; slope t, day-clustered: 2.12109 (threshold: slope t (by day) >= 2 confirms (with supporting check); <= -2 rejects)
- Supporting check: forecast-weighted mean next-day excess return, t by day: 0.00211279, passed: False
- Counts: distinct days with forecast > 0: 3287, cases (coin-days with forecast > 0): 27715
- Decided by: Neither rule met: the slope's t and the weighted mean's t do not reach the confirm (both) or reject thresholds.
- Reading: Every bar with forecast > 0 and a next close in its window is a case (1-bar horizon, so the grid is every bar), drift is the coin's mean next-day return over all its windows, both t's sum each day's contributions across coins into one cluster (with the G/(G-1) correction), and the plan's 'fewer than 300 days' is reported as not observable.
- Size: unusual move +0.06 % (t 0.49, the cases of one day together: 2707 days) per case over 1 bars, 0.010 of the coin's usual move (5.44 %); normal drift in its direction +0.14 %, total +0.19 %; 17956 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.121 (not below 1), 27715 cases (30 needed)
Plan: `steps_cards/03_test_plan/night7_chopreversal_run/plans/033-01_scaled-daily-fall-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/night7_chopreversal_run/common/backtests/033-01_scaled-daily-fall-next-day-rebound_1d`
Measure: `measure.py`
