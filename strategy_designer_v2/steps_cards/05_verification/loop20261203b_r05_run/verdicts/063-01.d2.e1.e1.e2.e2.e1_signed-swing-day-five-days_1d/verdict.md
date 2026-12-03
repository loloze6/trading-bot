---
plan: 063-01.d2.e1.e1.e2.e2.e1_signed-swing-day-five-days_1d
idea: 063-01.d2.e1.e1.e2.e2.e1_signed-swing-day-five-days
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3006 of 3006; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar excess forward return (minus coin's normal drift) on forecast: 0.000871501; slope t (day-clustered): 1.54566 (threshold: confirm: slope t >= 2 with check passing; reject: slope t <= -2)
- Supporting check: top-third minus bottom-third mean excess 5-bar return (> 0): 0.0210422, passed: True
- Counts: grid cases: 583, distinct days: 272
- Decided by: Inconclusive rule: the slope's t is between -2 and 2.
- Reading: Cases are grid bars (positions 0,5,10,... of each window) with nonzero forecast and regime_trend == 'rising' and regime_agitation == 'calm'; the slope's t uses a day-clustered sandwich standard error (residual x centred-forecast products summed per UTC day, no small-sample factor); the thirds are the floor(n/3) cases with the lowest and highest forecast by rank; the situation check compares the sign of forecast with the sign of the raw component (recomputed from closes where not recorded).
- Size: unusual move +0.49 % (t 0.91, the cases of one day together: 394 days) per case over 5 bars, 0.026 of the coin's usual move (10.58 %); normal drift in its direction +0.07 %, total +0.55 %; 630 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.546 (not below 1), 583 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e2.e2.e1_signed-swing-day-five-days_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e2.e2.e1_signed-swing-day-five-days_1d`
Measure: `measure.py`
