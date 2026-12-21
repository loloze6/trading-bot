---
plan: 133-03.g1.b1.d3_deep-agitated-choppy-rebound_1d
idea: 133-03.g1.b1.d3_deep-agitated-choppy-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (943 of 943; 90 % needed).
Evidence:
- Main measure: mean of (next-day return minus coin mean daily return) x position, in-regime positive-forecast bars: 0.00162343; t of the mean, cases of one day summed: 1.21084 (threshold: confirm: mean > 0 with t >= 2 (and top third above bottom third); reject: mean < 0 with t <= -2)
- Supporting check: top-third minus bottom-third mean excess next-day return (by forecast): 0.00364657, passed: True
- Counts: positive-forecast cases: 936, distinct days with a case: 625
- Decided by: The main measure's t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation check: a bar is a down day when the recorded raw scaled fall is > 0 (else, where not recorded, when the close-to-close return inside the window is < 0), expected side long; the main measure's t is the mean over a standard error with case deviations summed per UTC day; thirds are the first and last floor(n/3) cases after a stable sort by forecast.
- Size: unusual move +0.20 % (t 0.67, the cases of one day together: 398 days) per case over 1 bars, 0.046 of the coin's usual move (5.25 %); normal drift in its direction +0.15 %, total +0.35 %; 570 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.211 (not below 1), 625 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/133-03.g1.b1.d3_deep-agitated-choppy-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-03.g1.b1.d3_deep-agitated-choppy-rebound_1d`
Measure: `measure.py`
