---
plan: 096-02_rejected-high-volume-decline_1d
idea: 096-02_rejected-high-volume-decline
fit: exact
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (145 of 145; 90 % needed).
Evidence:
- Main measure: OLS slope of drift-adjusted 3-bar return on abs(forecast): -0.000157877; t of the slope, clustered by day: -0.10374 (threshold: t <= -2 confirms (with mean drift-adjusted return < 0), t >= +2 rejects, at least 30 cases)
- Supporting check: mean drift-adjusted 3-bar return below 0: 0.014516, passed: False
- Counts: cases: 134, days: 119
- Decided by: Slope t -0.10 lies between -2 and +2: inconclusive rule.
- Reading: Situation recomputed from prices as high above the max of the prior 20 recorded highs of the same window and close location (close-low)/(high-low) below 0.5, expected side short, with active bars whose first 20 window bars give no prior history left out of the agreement; cases are the first bar with forecast < 0 in each 3-bar grid cell (positions 0,3,6,... of each window) whose 3-bar return stays inside the window; the drift is the coin's mean 3-bar return on that grid over all its windows; the slope t uses an OLS of the drift-adjusted return on abs(forecast) with a cluster-robust (CR1) standard error clustered by UTC day; fewer than 30 cases is reported as not observable.
- Size: unusual move -1.45 % (t -1.40, the cases of one day together: 119 days) per case over 3 bars, -0.185 of the coin's usual move (8.36 %); normal drift in its direction -0.46 %, total -1.91 %; 134 cases
- Effect check (common/verdicts.md): unclear: no t, no t threshold in the plan's confirm rule, or no count: absence is not shown
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/096-02_rejected-high-volume-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/096-02_rejected-high-volume-decline_1d`
Measure: `measure.py`
