---
plan: 115-01.g1.b1_choppy-depth-slide-more-coins_1d
idea: 115-01.g1.b1_choppy-depth-slide-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (6264 of 6264; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess return on forecast (choppy grid cells): 0.000889914; OLS slope t: 1.25692 (threshold: confirm: slope t >= 2 with deepest-minus-shallowest fifth < 0; reject: slope t <= -2; inconclusive otherwise; at least 100 independent grid cases)
- Supporting check: mean excess return, deepest fifth minus shallowest fifth: -0.0131686, passed: True
- Counts: independent grid cases: 606
- Decided by: The slope's t is 1.26, between -2 and 2.
- Reading: Grid cells are positions 0,10,20,... of each window with a full 10-bar return inside it; the coin's mean 10-bar return is over all its grid cells in all windows; cases are grid cells with regime_trend == 'choppy' and forecast != 0; slope t is the OLS t of excess return on forecast pooled over coins; fifths are floor(n/5) cases each, by forecast sorted stably; fewer than 100 cases is reported as not observable.
- Size: unusual move -0.88 % (t -1.08, the cases of one day together: 405 days) per case over 10 bars, -0.055 of the coin's usual move (16.53 %); normal drift in its direction -1.52 %, total -2.41 %; 574 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.257 (not below 1), 606 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/115-01.g1.b1_choppy-depth-slide-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/115-01.g1.b1_choppy-depth-slide-more-coins_1d`
Measure: `measure.py`
