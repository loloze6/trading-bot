---
plan: 103-02.d3_wide-day-ten-day-hold_1d
idea: 103-02.d3_wide-day-ten-day-hold
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1556 of 1556; 90 % needed).
Evidence:
- Main measure: slope of 10-bar excess return on range_in_std forecast, day-clustered: -0.000862669; slope t (clustered by day): -0.293879 (threshold: confirm if t >= 2 (>= 60 cases, down-day slope > 0 with >= 20 down-day cases); reject if t <= -2)
- Supporting check: down-day slope positive: 0.000959779, passed: True
- Counts: cases: 156, down-day cases: 52, days: 76
- Decided by: Slope t between -2 and 2 with enough cases: inconclusive by the plan. No effect (common/verdicts.md): t in the idea's direction -0.294 (below 1), 52 cases (30 needed).
- Reading: Situation checked as close above the close 20 days earlier (same window, by timestamp; bars without it left out) with a positive raw range_in_std and a positive forecast; the 10-bar grid starts at each window's first row; the coin's mean 10-bar return is taken on that grid over all its windows; the slope t is OLS with intercept and standard errors clustered by UTC day (CR1 correction); a down day is a close below the previous row's close in the same window; every stated minimum count (60 cases, 20 down-day cases) gates the status to 'not observable' when not reached.
- Size: unusual move -0.39 % (t -0.23, the cases of one day together: 174 days) per case over 10 bars, -0.017 of the coin's usual move (14.55 %); normal drift in its direction +0.97 %, total +0.58 %; 240 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.294 (below 1), 52 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-02.d3_wide-day-ten-day-hold_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-02.d3_wide-day-ten-day-hold_1d`
Measure: `measure.py`
