---
plan: 107-01_long-lower-shadow-rebound_1d
idea: 107-01_long-lower-shadow-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3266 of 3266; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-day excess return (vs coin's mean 3-day return) on forecast, regime grid bars: 0.00169807; slope t, day-clustered: 1.99288 (threshold: slope t >= 2 confirms (with top-third mean excess > 0); t <= -2 rejects; else inconclusive)
- Supporting check: mean excess 3-day return of top-third forecast cases > 0: 0.00510109, passed: True
- Counts: grid cases in the regime: 1095, days of the cases: 480, top-third cases: 365
- Decided by: The slope's t is 1.99, between -2 and 2.
- Reading: Situation = bars with a positive lower shadow (raw lower_wick > 0, from prices where not recorded) and side long; grid = positions 0,3,6,... of each window, regime = regime_trend 'rising' and regime_agitation 'agitated' on the grid bar; coin mean = mean of its non-overlapping 3-bar returns over all windows; OLS with intercept, day-clustered SE (CR1); top third = the ceil(n/3) cases with the highest forecast (stable sort); the plan's 'fewer than 100 grid cases' is applied as a minimum count, hence 'not observable'.
- Size: unusual move -0.32 % (t -0.60, the cases of one day together: 579 days) per case over 3 bars, -0.030 of the coin's usual move (8.90 %); normal drift in its direction +0.47 %, total +0.14 %; 977 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.993 (not below 1), 365 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r06_run/plans/107-01_long-lower-shadow-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/107-01_long-lower-shadow-rebound_1d`
Measure: `measure.py`
