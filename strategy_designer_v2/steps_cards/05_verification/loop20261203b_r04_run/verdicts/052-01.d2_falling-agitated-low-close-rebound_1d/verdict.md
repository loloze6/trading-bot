---
plan: 052-01.d2_falling-agitated-low-close-rebound_1d
idea: 052-01.d2_falling-agitated-low-close-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: slope of excess next-day return on close location (low_close): -0.0083915; slope t, clustered by day: -0.90061 (threshold: confirm if slope t >= 2 (with bottom-quarter mean > 0); reject if slope t <= -2 or bottom-quarter mean t <= -2)
- Supporting check: mean excess next-day return, close location >= 0.75: 0.000493668, passed: True
- Counts: in-regime down-day cases: 1187, bottom-quarter cases (in regime): 551, forecast > 0 cases measured: 1187, days of the cases: 576, bottom-quarter cases measured: 551
- Decided by: Inconclusive: the slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.901 (below 1), 551 cases (30 needed).
- Reading: Situation check: a bar agrees when close < the prior close in the same window and forecast > 0 (active bars on a window's first row, with no prior close, are left out); main measure on all forecast > 0 bars with a next close in the window, low_close from last_history_value (recomputed from prices where missing), slope t from OLS with day-clustered (CR1) errors; the minimum counts count those cases whose record regime is falling and agitated (and, for the bottom quarter, low_close >= 0.75); the bottom-quarter t is the ordinary t of the mean (the workflow's default).
- Size: unusual move +0.10 % (t 0.40, the cases of one day together: 433 days) per case over 1 bars, 0.017 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.20 %; 814 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.901 (below 1), 551 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/052-01.d2_falling-agitated-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/052-01.d2_falling-agitated-low-close-rebound_1d`
Measure: `measure.py`
