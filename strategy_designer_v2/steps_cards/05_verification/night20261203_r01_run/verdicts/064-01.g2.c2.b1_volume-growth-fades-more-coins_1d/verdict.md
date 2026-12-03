---
plan: 064-01.g2.c2.b1_volume-growth-fades-more-coins_1d
idea: 064-01.g2.c2.b1_volume-growth-fades-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3795 of 3795; 90 % needed).
Evidence:
- Main measure: t of the slope of next 20-bar excess return on forecast: 1.69594; OLS slope t: 1.69594 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; min 60 grid cases in the regime)
- Supporting check: none
- Counts: grid cases in the regime: 180
- Decided by: The slope's t lies between -2 and 2 (plan's inconclusive rule).
- Reading: The situation check compares the forecast's sign with minus the sign of the raw log volume ratio (recorded value, recomputed from the window's volumes where missing); the sample is the grid bars (positions 0, 20, 40, ... of each window) with a non-zero forecast and regime_trend 'rising' and regime_agitation 'agitated' and a 20-bar forward return inside the window; the drift is the coin's mean 20-bar return over the same grid of all its windows; OLS with intercept, ordinary slope t.
- Size: unusual move +0.31 % (t 0.12, the cases of one day together: 147 days) per case over 20 bars, -0.012 of the coin's usual move (23.73 %); normal drift in its direction +0.56 %, total +0.87 %; 183 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.696 (not below 1), 180 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c2.b1_volume-growth-fades-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c2.b1_volume-growth-fades-more-coins_1d`
Measure: `measure.py`
