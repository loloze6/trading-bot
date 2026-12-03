---
plan: 102-03_range-low-sweep-reclaim_1d
idea: 102-03_range-low-sweep-reclaim
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (88 of 88; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar return on case bars (vs coin's mean 3-bar return), before costs: -0.0184781; t of the mean over case-days: -0.912465 (threshold: confirm: mean > 0 with t >= 2 over >= 30 case-days and slope > 0; reject: mean < 0 with t <= -2 over >= 30 case-days)
- Supporting check: OLS slope of excess 3-bar return on post_pipeline_value > 0: 0.00102512, passed: True
- Counts: case-days: 53, cases: 65
- Decided by: The t over case-days lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.912 (below 1), 53 cases (30 needed).
- Reading: Cases are long forecast rises of at least 2 points from the lowest positive forecast since the last bet (reset at flat), the first such bet in each 3-bar cell of a window counted from its first row; the reported value is the mean excess over cases, the t is over per-day summed deviations; the slope is fitted on cases with a recorded sweep_depth post_pipeline_value.
- Size: unusual move -1.85 % (t -0.94, the cases of one day together: 53 days) per case over 3 bars, -0.185 of the coin's usual move (8.52 %); normal drift in its direction +0.53 %, total -1.32 %; 65 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.912 (below 1), 53 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/102-03_range-low-sweep-reclaim_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/102-03_range-low-sweep-reclaim_1d`
Measure: `measure.py`
