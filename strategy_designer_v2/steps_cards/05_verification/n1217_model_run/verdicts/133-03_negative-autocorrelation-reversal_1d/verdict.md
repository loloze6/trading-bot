---
plan: 133-03_negative-autocorrelation-reversal_1d
idea: 133-03_negative-autocorrelation-reversal
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of forecast/10 x (next-day return - coin mean daily return): 0.000651919; t of the mean, one day's values summed into one case: 0.729101 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; else inconclusive)
- Supporting check: top-half minus bottom-half |forecast| mean of sign(forecast) x excess next-day return: 0.000246754, passed: True
- Counts: non-zero-forecast bars: 19325, distinct days: 3702
- Decided by: t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.729 (below 1), 3702 cases (30 needed).
- Reading: Counted bars are non-zero-forecast bars with a next close in the same window; the main value is the mean over bars with its t from deviations summed per UTC day; days are UTC calendar dates; the halves split the sorted |forecast| with the extra middle bar in the bottom half; the plan's 'inconclusive' for too few cases is reported as 'not observable' per the workflow.
- Size: unusual move +0.08 % (t 0.93, the cases of one day together: 3255 days) per case over 1 bars, 0.016 of the coin's usual move (5.47 %); normal drift in its direction -0.00 %, total +0.08 %; 11696 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.729 (below 1), 3702 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/133-03_negative-autocorrelation-reversal_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-03_negative-autocorrelation-reversal_1d`
Measure: `measure.py`
