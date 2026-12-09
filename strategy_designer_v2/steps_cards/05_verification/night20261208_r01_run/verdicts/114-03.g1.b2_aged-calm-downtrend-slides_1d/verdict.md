---
plan: 114-03.g1.b2_aged-calm-downtrend-slides_1d
idea: 114-03.g1.b2_aged-calm-downtrend-slides
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (6339 of 6339; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess return on forecast: 0.000989964; t with errors clustered by day: 0.498425 (threshold: confirm: slope > 0 with day-clustered t >= 2 (and oldest-minus-youngest third < 0); reject: slope < 0 with t <= -2)
- Supporting check: mean excess 10-bar return, largest-|forecast| third minus smallest third: -0.0113251, passed: True
- Counts: cases: 615, distinct days: 172
- Decided by: Inconclusive: the slope's day-clustered t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.498 (below 1), 615 cases (30 needed).
- Reading: Cases are bars at positions 0,10,20,... of each window with a non-zero forecast and a full 10-bar forward return inside the window, the coin's mean 10-bar return is taken on that same grid over all its windows, the slope is OLS with an intercept and a CR1 day-clustered t, the thirds split the cases sorted by |forecast| into three near-equal groups, and a shortfall of the minimum counts is reported as not observable.
- Size: unusual move -0.19 % (t -0.15, the cases of one day together: 221 days) per case over 10 bars, -0.002 of the coin's usual move (16.48 %); normal drift in its direction -1.15 %, total -1.34 %; 283 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.498 (below 1), 615 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-03.g1.b2_aged-calm-downtrend-slides_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g1.b2_aged-calm-downtrend-slides_1d`
Measure: `measure.py`
