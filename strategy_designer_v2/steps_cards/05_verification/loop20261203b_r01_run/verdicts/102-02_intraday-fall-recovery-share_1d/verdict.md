---
plan: 102-02_intraday-fall-recovery-share_1d
idea: 102-02_intraday-fall-recovery-share
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (568 of 568; 90 % needed).
Evidence:
- Main measure: cluster-by-day t of the slope of excess 3-bar return on forecast: -0.00465532; slope t, day-clustered: -1.24334 (threshold: confirm if slope t >= 2 and mean excess > 0; reject if slope t <= -2; at least 30 cases on separate days)
- Supporting check: mean excess 3-bar return of the cases above 0: 0.00942746, passed: True
- Counts: cases: 189, cases on separate days: 128
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.243 (below 1), 128 cases (30 needed).
- Reading: Situation = bar with (open-low)/open >= 5 % from prices, side long (forecast > 0); cases are bars at grid positions 0,3,6,... of each window with forecast > 0 and a close 3 bars later in the same window; the coin's mean 3-bar return is over the same grid of all its windows; 'cases of one day summed into one' is read as an OLS slope with day-clustered standard errors (each day's score contributions summed); 'separate days' are distinct UTC dates of the cases; fewer than 30 such days gives 'not observable'.
- Size: unusual move +0.79 % (t 0.63, the cases of one day together: 84 days) per case over 3 bars, 0.092 of the coin's usual move (8.52 %); normal drift in its direction +0.59 %, total +1.38 %; 103 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.243 (below 1), 128 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/102-02_intraday-fall-recovery-share_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/102-02_intraday-fall-recovery-share_1d`
Measure: `measure.py`
