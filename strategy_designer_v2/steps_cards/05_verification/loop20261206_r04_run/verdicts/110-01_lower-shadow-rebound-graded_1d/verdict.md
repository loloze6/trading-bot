---
plan: 110-01_lower-shadow-rebound-graded_1d
idea: 110-01_lower-shadow-rebound-graded
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2646 of 2646; 90 % needed).
Evidence:
- Main measure: t of the slope of excess 3-bar return on forecast: -0.454382; OLS slope t: -0.454382 (threshold: confirm if slope t >= 2 with top-minus-bottom third > 0; reject if t <= -2; at least 100 dated cases)
- Supporting check: top-third minus bottom-third mean excess 3-bar return: -0.00938343, passed: False
- Counts: independent dated cases in the regime: 301, coin cases before date averaging: 889
- Decided by: The slope's t is between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.454 (below 1), 301 cases (30 needed).
- Reading: The situation is a bar with a lower shadow above 0 with a long forecast (regime left to the regime columns); cases are grid bars (positions 0, 3, 6, ... of each window) in falling agitated regime with a recorded post_pipeline_value, the coin's drift is its mean 3-bar return on the same grid over all its windows, cases of one date are averaged (excess and forecast), and the thirds are the lowest and highest floor(n/3) dated cases by averaged forecast.
- Size: unusual move +0.52 % (t 1.20, the cases of one day together: 421 days) per case over 3 bars, 0.060 of the coin's usual move (8.95 %); normal drift in its direction +0.33 %, total +0.85 %; 826 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.454 (below 1), 301 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/110-01_lower-shadow-rebound-graded_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/110-01_lower-shadow-rebound-graded_1d`
Measure: `measure.py`
