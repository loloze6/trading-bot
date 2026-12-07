---
plan: 103-03.b1.e2_falling-agitated-stretch-age_1d
idea: 103-03.b1.e2_falling-agitated-stretch-age
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1902 of 1902; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-day excess return (return minus coin's normal 10-day drift) on forecast, pooled: 0.000921543; OLS t of slope: 0.405804 (threshold: confirm: t >= 2 with positive forecast-weighted excess; reject: t <= -2; else inconclusive)
- Supporting check: forecast-weighted mean excess 10-day return > 0: 0.0135007, passed: True
- Counts: grid cases inside the regime: 178, coins with cases: 12
- Decided by: Inconclusive rule: the slope's t lies between -2 and 2.
- Reading: Grid cases are the regime bars (regime_trend falling, regime_agitation agitated) with forecast > 0 at positions 0, 10, 20, ... of each window with a full 10-bar return inside the window, and the minimum of 40 cases and 4 coins is read on that sample; the normal drift is each coin's mean 10-day return on the same grid over all its windows; the slope's t is the ordinary least-squares t of excess on forecast.
- Size: unusual move -0.50 % (t -0.25, the cases of one day together: 63 days) per case over 10 bars, -0.024 of the coin's usual move (15.18 %); normal drift in its direction +1.14 %, total +0.65 %; 81 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +0.406 (below 1), 12 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/103-03.b1.e2_falling-agitated-stretch-age_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/103-03.b1.e2_falling-agitated-stretch-age_1d`
Measure: `measure.py`
