---
plan: 103-01.g1.b1_range-multiple-lift-more-coins_1d
idea: 103-01.g1.b1_range-multiple-lift-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2336 of 2336; 90 % needed).
Evidence:
- Main measure: OLS slope of the 5-bar forward excess return on the forecast, choppy calm cases on the non-overlapping 5-bar grid, standard errors clustered by date: 0.00179781; OLS slope t, date-clustered standard errors: 0.773785 (threshold: confirm: slope t >= 2 with top-minus-bottom third > 0; reject: slope t <= -2)
- Supporting check: mean excess 5-bar return, top third of forecasts minus bottom third: 0.0117466, passed: True
- Counts: grid cases across the coins in the regime: 454, dates of the cases: 246
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.774 (below 1), 246 cases (30 needed).
- Reading: Cases are bars at positions 0, 5, 10, ... of each window whose regime_trend is 'choppy' and regime_agitation 'calm' with a 5-bar return inside the window; the coin's mean 5-bar return uses all its grid bars in all windows; the slope's t uses date-clustered standard errors with the G/(G-1)*(N-1)/(N-2) correction; the top and bottom thirds are the floor(n/3) highest and lowest forecasts after sorting by forecast, then date, then coin; fewer than 100 grid cases is read as the plan's minimum count, so 'not observable'.
- Size: unusual move +0.52 % (t 0.79, the cases of one day together: 283 days) per case over 5 bars, 0.051 of the coin's usual move (11.55 %); normal drift in its direction +0.53 %, total +1.05 %; 351 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.774 (below 1), 246 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g1.b1_range-multiple-lift-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/103-01.g1.b1_range-multiple-lift-more-coins_1d`
Measure: `measure.py`
