---
plan: 103-01.b1_wide-range-day-more-coins_1d
idea: 103-01.b1_wide-range-day-more-coins
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1274 of 1274; 90 % needed).
Evidence:
- Main measure: slope of 5-bar excess return (over coin's holding mean) on forecast, in-regime grid bars: 0.000700605; OLS slope t: 0.799803 (threshold: confirm if slope t >= 2 (with >= 30 grid cases forecast > 0 and check passing); reject if t <= -2 (with >= 30 cases))
- Supporting check: mean excess 5-bar return on in-regime grid bars with forecast > 0 and close below prior close: -0.0248996, passed: False
- Counts: grid cases with forecast > 0: 246, in-regime grid bars: 654, wide down-day grid cases (forecast > 0, close < prior close): 109
- Decided by: Slope t = 0.80 lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.800 (below 1), 109 cases (30 needed).
- Reading: Grid = rows 0,5,10,... of each window with a full 5-bar forward return in the window; holding mean = coin's mean 5-bar return on that grid over all its windows and all regimes; regression pooled over all coins with an intercept on in-regime (rising & agitated) grid bars including forecast 0; a grid bar at a window's first row has no prior close and is not a down day.
- Size: unusual move +0.07 % (t 0.09, the cases of one day together: 313 days) per case over 5 bars, 0.018 of the coin's usual move (11.55 %); normal drift in its direction +0.80 %, total +0.87 %; 434 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.800 (below 1), 109 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r06_run/plans/103-01.b1_wide-range-day-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/103-01.b1_wide-range-day-more-coins_1d`
Measure: `measure.py`
