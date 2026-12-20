---
plan: 133-01.b1_positive-autocorrelation-day-reverses_1d
idea: 133-01.b1_positive-autocorrelation-day-reverses
fit: exact
status: no effect
---
Situation check: 97 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of (forecast/10) x excess next-day return: 0.000638208; t of the mean, cases summed per day: 0.619576 (threshold: mean > 0 with t >= 2 to confirm; mean < 0 with t <= -2 to reject)
- Supporting check: mean sign(forecast) x excess return, |forecast| above median minus below: 0.000734229, passed: True
- Counts: distinct days with a nonzero forecast: 2541, cases: 8740
- Decided by: The main measure's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.620 (below 1), 8740 cases (30 needed).
- Reading: Situation checked on active bars with a same-window prior close: autocorrelation recomputed from the window's closes where 60 pairs exist, else its sign taken from the recorded raw value times today's return sign, and the side as minus today's return; the t clusters cases by summing their deviations per UTC day across coins; the supporting split uses cases strictly above vs strictly below the median |forecast|; the 300-day minimum counts distinct days among the measured cases.
- Size: unusual move +0.04 % (t 0.34, the cases of one day together: 1825 days) per case over 1 bars, 0.005 of the coin's usual move (4.97 %); normal drift in its direction +0.00 %, total +0.05 %; 4589 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.620 (below 1), 8740 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/133-01.b1_positive-autocorrelation-day-reverses_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-01.b1_positive-autocorrelation-day-reverses_1d`
Measure: `measure.py`
