---
plan: 107-03_shadow-trend-resumption-ten-days_1d
idea: 107-03_shadow-trend-resumption-ten-days
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3266 of 3266; 90 % needed).
Evidence:
- Main measure: t of the slope of 10-bar excess return on lower_wick post_pipeline_value (pooled OLS): -1.61132; OLS slope t: -1.61132 (threshold: slope t >= 2 with positive supporting check confirms; t <= -2 rejects; at least 100 in-regime grid cases)
- Supporting check: mean excess 10-bar return of top third by lower_wick minus mean of all in-regime cases: -0.0167958, passed: False
- Counts: in-regime grid cases: 327
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.611 (below 1), 327 cases (30 needed).
- Reading: Situation bars are bars whose recorded raw lower_wick (recomputed from prices where not recorded) is above 0, on the long side; in-regime means regime_trend 'rising' and regime_agitation 'agitated'; grid cases need a 10-bar return inside the window and a lower_wick post_pipeline_value (rebuilt from the raw values where not recorded); the coin's mean 10-bar return is the mean over its non-overlapping grid of all windows; the top third is the floor(n/3) cases with the largest lower_wick values.
- Size: unusual move -0.62 % (t -0.44, the cases of one day together: 229 days) per case over 10 bars, -0.037 of the coin's usual move (15.75 %); normal drift in its direction +1.45 %, total +0.83 %; 364 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.611 (below 1), 327 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r06_run/plans/107-03_shadow-trend-resumption-ten-days_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/107-03_shadow-trend-resumption-ten-days_1d`
Measure: `measure.py`
