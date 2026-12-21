---
plan: 133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated_1d
idea: 133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (2215 of 2215; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of excess 5-bar return on forecast (forecast > 0, non-overlapping 5-bar grid): -0.00193979; OLS slope t: -1.88508 (threshold: slope t >= 2 with mean excess > 0 confirms; slope t <= -2 rejects; at least 30 cases)
- Supporting check: mean excess 5-bar return > 0: 0.0103111, passed: True
- Counts: cases: 423, coins: 12
- Decided by: The slope's t is between -2 and 2: inconclusive. No effect (common/verdicts.md): t in the idea's direction -1.885 (below 1), 423 cases (30 needed).
- Reading: The 20-day return is computed from closes inside the window, and on a window's first 20 bars the detector's recorded 'trending' decision stands in for it; cases are the grid bars (positions 0, 5, 10, ... of each window) with forecast > 0 and a full 5-bar return in the window; the coin's mean 5-bar return is taken on the same grid over all its windows; the plan's 'fewer than 30 cases' is reported as not observable, per the workflow's minimum-count rule.
- Size: unusual move -0.00 % (t -0.00, the cases of one day together: 547 days) per case over 5 bars, -0.002 of the coin's usual move (11.92 %); normal drift in its direction +0.57 %, total +0.57 %; 933 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.885 (below 1), 423 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated_1d`
Measure: `measure.py`
