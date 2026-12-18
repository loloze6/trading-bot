---
plan: 133-01_two-year-yield-rise-fall_1d
idea: 133-01_two-year-yield-rise-fall
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled slope of drift-removed next 20-bar return on post_pipeline_value (non-overlapping grid): 0.00103186; slope t, date-clustered: 0.758208 (threshold: confirm: slope > 0 with t >= 2 (dates as cases) and supporting difference > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean drift-removed 20-bar return, forecast >= +5 minus forecast <= -5: 0.0174649, passed: True
- Counts: distinct grid dates with a nonzero forecast: 158, cases with forecast >= +5: 334, cases with forecast <= -5: 457, grid cases: 1211, grid dates: 165
- Decided by: The slope's t lies between -2 and 2 (dates as cases), meeting neither the confirm nor the reject rule. No effect (common/verdicts.md): t in the idea's direction +0.758 (below 1), 334 cases (30 needed).
- Reading: The slope is an OLS slope with intercept over all grid cases with a recorded post_pipeline_value (zeros included), its t uses a date-clustered standard error (score deviations summed per grid date, G/(G-1) correction), the drift is each coin's mean grid 20-bar return over all its windows, and the plan's minimum counts lead to 'not observable' as the workflow requires.
- Size: unusual move +0.38 % (t 0.21, the cases of one day together: 145 days) per case over 20 bars, 0.007 of the coin's usual move (25.15 %); normal drift in its direction -0.30 %, total +0.08 %; 1096 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.758 (below 1), 334 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_yields_run/plans/133-01_two-year-yield-rise-fall_1d.md`
Record: `steps_cards/04_backtest/n1218_yields_run/backtests/133-01_two-year-yield-rise-fall_1d`
Measure: `measure.py`
