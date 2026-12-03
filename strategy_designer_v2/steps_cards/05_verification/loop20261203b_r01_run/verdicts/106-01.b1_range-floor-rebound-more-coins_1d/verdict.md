---
plan: 106-01.b1_range-floor-rebound-more-coins_1d
idea: 106-01.b1_range-floor-rebound-more-coins
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (703 of 703; 90 % needed).
Evidence:
- Main measure: slope of 3-bar excess return on forecast (day-clustered): 0.00140726; slope t (day-clustered): 0.998056 (threshold: confirm: slope > 0 with t >= 2 and top-third mean excess > 0; reject: slope < 0 with t <= -2)
- Supporting check: top-third mean excess 3-bar return: 0.0162017, passed: True
- Counts: cases: 215, distinct days: 151
- Decided by: Inconclusive: the slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.998 (below 1), 215 cases (30 needed).
- Reading: Cases are grid bars (positions 0,3,6,... of each window) with post_pipeline_value > 0 (forecast if missing) and a 3-bar return inside the window; the slope's t is an OLS slope with a day-clustered (CR1) standard error; the top third is the n//3 cases with the largest forecast; fewer than 100 cases or 60 days is reported as not observable.
- Size: unusual move +0.21 % (t 0.38, the cases of one day together: 275 days) per case over 3 bars, 0.032 of the coin's usual move (8.52 %); normal drift in its direction +0.50 %, total +0.72 %; 378 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.998 (below 1), 215 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/106-01.b1_range-floor-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/106-01.b1_range-floor-rebound-more-coins_1d`
Measure: `measure.py`
