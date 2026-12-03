---
plan: 063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues_1d
idea: 063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1731 of 1731; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-bar forward return on forecast (rising calm, forecast > 0, 5-bar grid): 0.00147443; slope t, residual scores summed per day (day-clustered): 1.32946 (threshold: confirm if slope t >= 2 and top-third mean excess > 0; reject if slope t <= -2; else inconclusive)
- Supporting check: mean excess 5-bar return over top third of forecast > 0: 0.0179377, passed: True
- Counts: grid cases with forecast above 0: 337, cases in the top third: 113, days of the cases: 192
- Decided by: The slope's t is between -2 and 2.
- Reading: The top third is the cases with forecast at or above the 2/3 quantile of the cases' forecasts, the coin's mean 5-bar return is taken over every grid bar of all its windows, and the slope's t sums each day's (x - mean x) x residual products before squaring (day-clustered, with a G/(G-1) correction).
- Size: unusual move +0.21 % (t 0.32, the cases of one day together: 262 days) per case over 5 bars, 0.002 of the coin's usual move (10.58 %); normal drift in its direction +0.84 %, total +1.05 %; 353 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.329 (not below 1), 113 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues_1d`
Measure: `measure.py`
