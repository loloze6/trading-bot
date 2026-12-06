---
plan: 063-01.d2.e1.e1.e1_calm-rise-raw-week-strength_1d
idea: 063-01.d2.e1.e1.e1_calm-rise-raw-week-strength
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1649 of 1649; 90 % needed).
Evidence:
- Main measure: slope of next-5-bar excess return on forecast: 0.00195847; slope t (day-clustered): 1.84835 (threshold: t >= 2 with check passing confirms; t <= -2 rejects; otherwise inconclusive)
- Supporting check: top-third mean excess return (>0 and > bottom third): 0.0163242, passed: True
- Counts: grid cells: 333, distinct days: 187
- Decided by: The slope's t is strictly between -2 and 2.
- Reading: Normal drift is the coin's mean 5-bar return on the same non-overlapping grid over all its windows; the slope's t uses day-clustered standard errors (x-deviation times residual summed per UTC day, no small-sample factor); thirds are split by sorted forecast with near-equal sizes (numpy array_split).
- Size: unusual move +0.52 % (t 0.81, the cases of one day together: 290 days) per case over 5 bars, 0.029 of the coin's usual move (10.58 %); normal drift in its direction +0.85 %, total +1.37 %; 402 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.848 (not below 1), 187 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1_calm-rise-raw-week-strength_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1_calm-rise-raw-week-strength_1d`
Measure: `measure.py`
