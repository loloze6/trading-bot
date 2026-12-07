---
plan: 107-02.e2.e1.e1_calm-rise-path-efficiency_1d
idea: 107-02.e2.e1.e1_calm-rise-path-efficiency
fit: exact
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1795 of 1795; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar forward return minus coin's mean 10-bar return (holding) on forecast, day-summed grid cases with forecast > 0: -0.00184166; OLS slope t: -1.22565 (threshold: confirm: t >= 2 with partial coefficient > 0; reject: t <= -2; inconclusive otherwise; at least 100 distinct grid days with forecast > 0)
- Supporting check: forecast's partial coefficient with past 10-day return added: -0.00389317, passed: False
- Counts: independent grid cases (distinct days) with forecast > 0: 98, grid cases with forecast > 0 (coin-days): 170, distinct days in supporting regression: 87
- Decided by: Only 98 distinct grid days with forecast > 0, below the plan's minimum of 100.
- Reading: The 10-day return is recomputed from closes inside each window and active bars whose first 10 rows lack it are left out of the agreement; cases on the same day are combined by summing the excess forward return, the forecast and the past 10-day return per day before an OLS with intercept; holding is the coin's mean 10-bar return over its non-overlapping grid in all windows; grid cases lacking a past 10-day return are left out of the supporting regression only.
- Size: unusual move +1.37 % (t 0.96, the cases of one day together: 189 days) per case over 10 bars, 0.078 of the coin's usual move (16.91 %); normal drift in its direction +1.74 %, total +3.11 %; 250 cases
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-02.e2.e1.e1_calm-rise-path-efficiency_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-02.e2.e1.e1_calm-rise-path-efficiency_1d`
Measure: `measure.py`
