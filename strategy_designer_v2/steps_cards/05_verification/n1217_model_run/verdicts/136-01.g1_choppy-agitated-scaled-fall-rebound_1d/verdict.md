---
plan: 136-01.g1_choppy-agitated-scaled-fall-rebound_1d
idea: 136-01.g1_choppy-agitated-scaled-fall-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (943 of 943; 90 % needed).
Evidence:
- Main measure: OLS slope of 2-bar excess forward return on forecast (forecast>0, non-overlapping 2-bar grid): 0.00108417; day-clustered OLS t of slope: 1.66767 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 30 independent days with cases)
- Supporting check: mean excess 2-bar return on cases closing at or above mid-range: 0.00937542, passed: True
- Counts: independent days with cases: 316, cases (forecast > 0, on the 2-bar grid): 473, supporting check cases (close >= mid-range): 117
- Decided by: The slope's t lies between -2 and 2 (or its sign disagrees with the t's side), meeting neither confirm nor reject.
- Reading: Cases are grid bars (positions 0,2,4,... of each window) with forecast > 0 and a 2-bar return inside the window, the drift is each coin's mean 2-bar grid return over all its windows, the slope's t is a day-clustered (scores summed per UTC day, G/(G-1) corrected) OLS t, and both the 30 days and the 20 supporting cases are treated as the plan's minimum counts.
- Size: unusual move +0.80 % (t 1.92, the cases of one day together: 395 days) per case over 2 bars, 0.109 of the coin's usual move (7.36 %); normal drift in its direction +0.30 %, total +1.10 %; 563 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.668 (not below 1), 117 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/136-01.g1_choppy-agitated-scaled-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.g1_choppy-agitated-scaled-fall-rebound_1d`
Measure: `measure.py`
