---
plan: 059-02.b1.b2_falling-calm-declines-three-days_1d
idea: 059-02.b1.b2_falling-calm-declines-three-days
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (5204 of 5204; 90 % needed).
Evidence:
- Main measure: size-weighted short excess 3-bar return (mean score): 0.00305859; t of the mean, cases of one day summed together: 0.816286 (threshold: t >= 2 (with deep-minus-shallow > 0) confirms; t <= -2 rejects; at least 30 cases on 30 distinct days)
- Supporting check: deep minus shallow mean excess 3-bar fall (halves by |forecast|): 0.00800172, passed: True
- Counts: cases: 1695, distinct days: 541
- Decided by: The main measure's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.816 (below 1), 1695 cases (30 needed).
- Reading: Cases are grid bars (positions 0,3,6,... of each window with t+3 inside it) with a nonzero forecast, the coin mean is the mean 3-bar return on that grid over all its windows, the t uses a day-clustered standard error (deviations summed per UTC day), and the halves are the top and bottom n//2 cases by |forecast| (stable sort, middle case dropped when n is odd).
- Size: unusual move +0.44 % (t 1.35, the cases of one day together: 573 days) per case over 3 bars, 0.052 of the coin's usual move (8.36 %); normal drift in its direction -0.21 %, total +0.23 %; 1152 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.816 (below 1), 1695 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/059-02.b1.b2_falling-calm-declines-three-days_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/059-02.b1.b2_falling-calm-declines-three-days_1d`
Measure: `measure.py`
