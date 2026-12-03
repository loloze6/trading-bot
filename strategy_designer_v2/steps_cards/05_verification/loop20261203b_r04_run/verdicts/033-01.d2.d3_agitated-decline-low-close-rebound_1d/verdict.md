---
plan: 033-01.d2.d3_agitated-decline-low-close-rebound_1d
idea: 033-01.d2.d3_agitated-decline-low-close-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1214 of 1214; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return (over coin's all-window mean daily return): 0.00018227; t of weighted mean (deviations summed per day): 0.075241 (threshold: confirm: > 0 with t >= 2 and check > 0; reject: < 0 with t <= -2; else inconclusive; < 30 active bars not observable)
- Supporting check: mean excess return, upper half of forecasts minus lower half: 0.000212508, passed: True
- Counts: active bars: 1194, days: 574
- Decided by: The t of the forecast-weighted mean excess return lies between -2 and 2 (or is undefined). No effect (common/verdicts.md): t in the idea's direction +0.075 (below 1), 574 cases (30 needed).
- Reading: Situation = raw low_close position < 0 (lower half) with forecast > 0, raw from last_history_value or from prices where unrecorded; active bars for the minimum = falling+agitated bars with forecast > 0 and a next-day return in the same window; t = weighted mean / clustered SE where per-day sums of w*(excess - mean) form the variance (D/(D-1) correction); halves split by forecast rank (stable sort, lower = first floor(n/2)); the plan's '<30 active bars' minimum is reported as not observable.
- Size: unusual move +0.03 % (t 0.13, the cases of one day together: 425 days) per case over 1 bars, 0.004 of the coin's usual move (4.73 %); normal drift in its direction +0.11 %, total +0.14 %; 805 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.075 (below 1), 574 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/033-01.d2.d3_agitated-decline-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/033-01.d2.d3_agitated-decline-low-close-rebound_1d`
Measure: `measure.py`
