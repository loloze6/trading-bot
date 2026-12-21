---
plan: 136-01.g1.e1_choppy-agitated-next-day-rebound_1d
idea: 136-01.g1.e1_choppy-agitated-next-day-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (943 of 943; 90 % needed).
Evidence:
- Main measure: t of the daily mean of summed forecast x excess next-bar return (choppy agitated cases): 0.0890492; t of the mean across days: 1.61228 (threshold: confirm t >= 2 with upper-minus-lower > 0; reject t <= -2; otherwise inconclusive)
- Supporting check: mean excess next-bar return, upper half minus lower half of forecasts: 0.00671552, passed: True
- Counts: cases: 936, distinct days: 625
- Decided by: the main measure's t is between -2 and 2 (inconclusive rule)
- Reading: Situation = bars whose raw fall_pct (recorded, else recomputed from closes) is > 0 with forecast > 0; the coin's mean daily return is the mean of all its next-bar returns over all its windows; days are UTC calendar days of the case bars; the upper/lower halves are the cases sorted by forecast (stable, ties by coin and time) and split at n//2, the middle case left out when n is odd; below the plan's minimum counts the status is 'not observable'.
- Size: unusual move +0.19 % (t 0.67, the cases of one day together: 437 days) per case over 1 bars, 0.042 of the coin's usual move (5.25 %); normal drift in its direction +0.15 %, total +0.34 %; 639 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.612 (not below 1), 936 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/136-01.g1.e1_choppy-agitated-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.g1.e1_choppy-agitated-next-day-rebound_1d`
Measure: `measure.py`
