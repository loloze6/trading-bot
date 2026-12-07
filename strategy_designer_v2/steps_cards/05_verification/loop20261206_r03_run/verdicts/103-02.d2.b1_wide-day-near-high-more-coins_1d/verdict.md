---
plan: 103-02.d2.b1_wide-day-near-high-more-coins_1d
idea: 103-02.d2.b1_wide-day-near-high-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (4189 of 4189; 90 % needed).
Evidence:
- Main measure: pooled slope of 5-day excess return (vs coin's normal 5-day drift) on forecast: 0.00172223; OLS slope t, standard errors clustered by day: 1.89104 (threshold: confirm if slope t >= 2 and top-third mean excess > 0; reject if slope t <= -2)
- Supporting check: mean 5-day excess return of top-third-forecast grid cases > 0: 0.0115034, passed: True
- Counts: grid cases: 817, coins: 12, days: 349, top-third grid cases: 273
- Decided by: The slope's t lies between -2 and 2.
- Reading: Grid = bars at positions 0,5,10,... of each window with a 5-bar return inside the window; normal drift = the coin's mean non-overlapping 5-bar return over all its windows; slope from pooled OLS with an intercept and day-clustered errors; top third = cases with forecast at or above the pooled 2/3 quantile; the plan's 'fewer than 100 cases or 5 coins' is reported as not observable.
- Size: unusual move +0.13 % (t 0.17, the cases of one day together: 372 days) per case over 5 bars, 0.030 of the coin's usual move (11.90 %); normal drift in its direction +0.71 %, total +0.83 %; 520 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.891 (not below 1), 273 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/103-02.d2.b1_wide-day-near-high-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/103-02.d2.b1_wide-day-near-high-more-coins_1d`
Measure: `measure.py`
