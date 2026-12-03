---
plan: 064-01.g2.c1.c2.c1.b1_volume-swell-fades-more-coins_1d
idea: 064-01.g2.c1.c2.c1.b1_volume-swell-fades-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3795 of 3795; 90 % needed).
Evidence:
- Main measure: slope of next-10-bar return minus holding on forecast (grid, rising agitated, forecast != 0): -0.000509027; OLS slope t, standard errors clustered by day: -0.0866402 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 60 cases)
- Supporting check: none
- Counts: grid cases in the regime: 371, days: 158
- Decided by: The slope's t is between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.087 (below 1), 371 cases (30 needed).
- Reading: OLS with an intercept of (next-10-bar return minus the coin's mean 10-bar grid return over all its windows) on the forecast, at grid positions 0, 10, 20, ... with a full 10 bars ahead in the window, the slope's t from day-clustered (CR1) standard errors as 'cases of one day together'.
- Size: unusual move -2.48 % (t -1.42, the cases of one day together: 102 days) per case over 10 bars, -0.162 of the coin's usual move (15.04 %); normal drift in its direction +0.11 %, total -2.37 %; 118 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.087 (below 1), 371 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c2.c1.b1_volume-swell-fades-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c1.c2.c1.b1_volume-swell-fades-more-coins_1d`
Measure: `measure.py`
