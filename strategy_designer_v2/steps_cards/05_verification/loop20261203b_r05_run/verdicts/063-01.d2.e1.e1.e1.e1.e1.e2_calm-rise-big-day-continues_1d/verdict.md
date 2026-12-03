---
plan: 063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues_1d
idea: 063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1585 of 1585; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-bar forward return on forecast, in-regime 5-bar grid bars: 0.00118024; OLS slope t: 1.83897 (threshold: slope t >= 2 (with supporting check > 0) confirms; slope t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean excess 5-bar return, top third minus bottom third by forecast (forecast > 0): 0.0189642, passed: True
- Counts: in-regime grid bars: 583, in-regime grid bars with forecast > 0: 301
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive.
- Reading: The regression uses all in-regime grid bars (forecast 0 included) with the coin's drift as the mean of its non-overlapping 5-bar grid returns over all windows; thirds are the floor(n/3) lowest and highest forecasts after a stable sort by forecast; a shortfall of the 100-case minimum is reported as not observable.
- Size: unusual move +0.41 % (t 0.73, the cases of one day together: 370 days) per case over 5 bars, 0.014 of the coin's usual move (10.58 %); normal drift in its direction +0.86 %, total +1.27 %; 581 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.839 (not below 1), 301 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues_1d`
Measure: `measure.py`
