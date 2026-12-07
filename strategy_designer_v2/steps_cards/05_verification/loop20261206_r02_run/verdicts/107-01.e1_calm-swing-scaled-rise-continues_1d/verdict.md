---
plan: 107-01.e1_calm-swing-scaled-rise-continues_1d
idea: 107-01.e1_calm-swing-scaled-rise-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1914 of 1914; 90 % needed).
Evidence:
- Main measure: slope of 10-day excess return (over holding) on forecast, regime bars with forecast > 0, 10-bar grid: 0.00484839; OLS slope t, date-clustered: 1.97388 (threshold: t >= 2 confirms (with supporting check), t <= -2 rejects)
- Supporting check: book minus holding mean daily return on rising-calm days: -0.00055997, passed: False
- Counts: grid cases with forecast > 0: 185, distinct dates: 97, regime days: 1382
- Decided by: The slope's t lies between -2 and 2.
- Reading: Regime = regime_trend 'rising' and regime_agitation 'calm' on the grid bar; holding = the coin's mean non-overlapping 10-bar grid return over all its windows; the t uses date-clustered (summed per date) residual scores with a G/(G-1) correction; the minimum is read as at least 40 cases and at least 20 dates, either shortfall making it not observable; book daily return = postRebalance_total_value close-to-close per coin-day, averaged over coins in the regime that day.
- Size: unusual move +1.24 % (t 0.83, the cases of one day together: 185 days) per case over 10 bars, 0.071 of the coin's usual move (16.91 %); normal drift in its direction +1.70 %, total +2.94 %; 242 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.974 (not below 1), 185 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-01.e1_calm-swing-scaled-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-01.e1_calm-swing-scaled-rise-continues_1d`
Measure: `measure.py`
