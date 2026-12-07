---
plan: 104-01.b1.b1.e1_close-high-in-three-day-range_1d
idea: 104-01.b1.b1.e1_close-high-in-three-day-range
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2263 of 2263; 90 % needed).
Evidence:
- Main measure: slope t of excess 3-bar forward return on raw 3-day range position (in-regime, non-overlapping, day-clustered): 0.000260544; slope t (day-clustered): 0.692616 (threshold: t >= 2 (with top-third minus bottom-third > 0) confirms; t <= -2 rejects)
- Supporting check: mean excess return top third minus bottom third: 0.00880202, passed: True
- Counts: non-overlapping in-regime cases: 1373, distinct days: 591
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.693 (below 1), 1373 cases (30 needed).
- Reading: Raw position is the recorded last_history_value (recomputed from the window's prices as sf*(2*(close-low3)/(high3-low3)-1) where not recorded), sf is taken as the largest |raw| in the record, the slope's t uses day-clustered standard errors (each day's score summed), and the top-minus-bottom check is a plain difference of case means.
- Size: unusual move +0.40 % (t 0.82, the cases of one day together: 534 days) per case over 3 bars, 0.059 of the coin's usual move (8.79 %); normal drift in its direction +0.39 %, total +0.79 %; 883 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.693 (below 1), 1373 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/104-01.b1.b1.e1_close-high-in-three-day-range_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/104-01.b1.b1.e1_close-high-in-three-day-range_1d`
Measure: `measure.py`
