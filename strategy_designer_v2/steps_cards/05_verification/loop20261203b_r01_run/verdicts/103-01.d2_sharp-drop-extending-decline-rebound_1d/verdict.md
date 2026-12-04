---
plan: 103-01.d2_sharp-drop-extending-decline-rebound_1d
idea: 103-01.d2_sharp-drop-extending-decline-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1073 of 1073; 90 % needed).
Evidence:
- Main measure: slope of excess 3-day return on forecast, grid bars with forecast > 0: 0.00061084; slope t, cases of one day summed together: 0.746885 (threshold: confirm: slope > 0 with t >= 2 (and mean excess > 0); reject: slope < 0 with t <= -2)
- Supporting check: mean excess 3-day return of the cases above 0: 0.00518674, passed: True
- Counts: cases (grid bars with forecast > 0): 321, days: 217
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.747 (below 1), 321 cases (30 needed).
- Reading: Cases are grid bars (positions 0, 3, 6, ... of each window) with forecast > 0 and a close 3 bars later in the same window, the coin's mean 3-day return is the mean over all its windows' grid bars, the slope's t is a by-day clustered OLS sandwich (residual-times-centred-forecast summed per UTC day, with a G/(G-1) factor), and the plan's 'fewer than 100 cases' minimum is reported as not observable.
- Size: unusual move +0.22 % (t 0.50, the cases of one day together: 409 days) per case over 3 bars, 0.033 of the coin's usual move (8.52 %); normal drift in its direction +0.54 %, total +0.76 %; 581 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.747 (below 1), 321 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/103-01.d2_sharp-drop-extending-decline-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/103-01.d2_sharp-drop-extending-decline-rebound_1d`
Measure: `measure.py`
