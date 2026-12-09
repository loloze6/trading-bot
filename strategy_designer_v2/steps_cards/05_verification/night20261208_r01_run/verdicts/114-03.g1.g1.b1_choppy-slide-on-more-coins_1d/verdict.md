---
plan: 114-03.g1.g1.b1_choppy-slide-on-more-coins_1d
idea: 114-03.g1.g1.b1_choppy-slide-on-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (3558 of 3558; 90 % needed).
Evidence:
- Main measure: slope of 10-bar excess return on the forecast (choppy, forecast < 0): -0.00154665; OLS slope t, standard errors with cases of the same day summed (clustered by day): -1.24138 (threshold: confirm t >= 2, reject t <= -2, over at least 100 independent cases)
- Supporting check: mean excess 10-bar return of the most negative third of the forecast < 0: -0.00620335, passed: True
- Counts: independent cases: 357, days: 162
- Decided by: Inconclusive: the slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.241 (below 1), 357 cases (30 needed).
- Reading: Cases are grid bars (positions 0,10,20,... of each window, with a full 10-bar forward return) where regime_trend is 'choppy' and fall20's post_pipeline_value (the forecast where it is not recorded) is below 0; holding is the coin's mean 10-bar return on the same grid over all its windows; 'cases on the same day summed together' is read as a slope from all cases with its standard error from per-day summed scores (clustered by day); the 100 independent cases are the grid cases; the most negative third is the cases at or below the forecast's 1/3 quantile.
- Size: unusual move +0.30 % (t 0.32, the cases of one day together: 311 days) per case over 10 bars, 0.014 of the coin's usual move (16.53 %); normal drift in its direction -1.53 %, total -1.23 %; 449 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.241 (below 1), 357 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-03.g1.g1.b1_choppy-slide-on-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g1.g1.b1_choppy-slide-on-more-coins_1d`
Measure: `measure.py`
