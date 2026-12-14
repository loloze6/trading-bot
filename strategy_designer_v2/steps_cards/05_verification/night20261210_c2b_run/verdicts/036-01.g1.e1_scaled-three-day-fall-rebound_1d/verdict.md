---
plan: 036-01.g1.e1_scaled-three-day-fall-rebound_1d
idea: 036-01.g1.e1_scaled-three-day-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1359 of 1359; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-bar return on forecast (grid, regime, forecast > 0): 0.00115338; OLS slope t: 1.08599 (threshold: slope t >= 2 (with forecast-weighted mean excess > 0) confirms; t <= -2 rejects)
- Supporting check: forecast-weighted mean excess 5-bar return > 0: 0.0220659, passed: True
- Counts: grid cases with a positive forecast: 251
- Decided by: The slope's t is between -2 and 2.
- Reading: Cases pool all coins and windows on each window's 5-bar grid from its first row, keeping grid bars with regime_trend 'falling', regime_agitation 'agitated', forecast > 0 and a close 5 bars later in the window; each coin's mean 5-bar return is over its grid bars in all windows; the slope's t is the OLS slope over its standard error; the plan's 'fewer than 30 cases' rule is applied as the minimum count (not observable).
- Size: unusual move +0.72 % (t 1.08, the cases of one day together: 255 days) per case over 5 bars, 0.067 of the coin's usual move (11.59 %); normal drift in its direction +0.41 %, total +1.13 %; 407 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.086 (not below 1), 251 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/036-01.g1.e1_scaled-three-day-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/036-01.g1.e1_scaled-three-day-fall-rebound_1d`
Measure: `measure.py`
