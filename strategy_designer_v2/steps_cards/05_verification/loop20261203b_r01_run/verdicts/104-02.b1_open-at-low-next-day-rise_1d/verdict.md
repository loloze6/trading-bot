---
plan: 104-02.b1_open-at-low-next-day-rise_1d
idea: 104-02.b1_open-at-low-next-day-rise
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1058 of 1058; 90 % needed).
Evidence:
- Main measure: clustered-by-day t of the slope of next-day excess return on the open's share of the range: -0.0201431; t of slope, SE clustered by day: -2.18353 (threshold: confirm: slope < 0 with t <= -2 and supporting check positive; reject: slope > 0 with t >= 2)
- Supporting check: allocation-weighted next-day return minus coin's mean daily return: -0.000604448, passed: False
- Counts: in-regime up-day cases: 1052, distinct days: 710
- Decided by: The slope is negative with t <= -2 but the supporting check fails, which the plan calls inconclusive.
- Reading: Bars whose up-day test needs the prior close (first bar of a window) are left out of the situation check; 'in-regime up-day bars' are read literally as rows whose detector `regime` is 'trending' with a recorded wick value and a next close in the same window; the supporting check pools coins as the allocation-weighted mean of (next-day return minus the coin's all-window mean daily return) and passes when above 0.
- Size: unusual move -0.11 % (t -0.42, the cases of one day together: 423 days) per case over 1 bars, -0.032 of the coin's usual move (4.73 %); normal drift in its direction +0.18 %, total +0.07 %; 601 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.184 (not below 1), 1052 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/104-02.b1_open-at-low-next-day-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/104-02.b1_open-at-low-next-day-rise_1d`
Measure: `measure.py`
