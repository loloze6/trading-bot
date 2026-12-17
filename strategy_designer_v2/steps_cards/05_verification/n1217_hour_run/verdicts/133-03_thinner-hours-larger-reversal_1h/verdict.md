---
plan: 133-03_thinner-hours-larger-reversal_1h
idea: 133-03_thinner-hours-larger-reversal
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of drift-adjusted 8-bar forward return on forecast, pooled grid: 4.66554e-05; OLS t of slope: 4.63236 (threshold: confirm: slope > 0 with t >= 2 and check passes; reject: slope < 0 with t <= -2 or raw coefficient t <= -2)
- Supporting check: t of raw value coefficient in regression of drift-adjusted 8-bar return on raw value and plain reversal: -0.901837, passed: False
- Counts: independent grid cases: 86143, supporting check grid cases: 64303, active bars: 686316
- Decided by: Inconclusive: main t >= 2 but the supporting check's t is not >= 2.
- Reading: Situation side taken as the opposite of the sign of the past 4-bar close-to-close return within the window (raw value's sign on the first 4 rows); drift is the coin's mean 8-bar return on the non-overlapping grid of all its windows; the main regression uses every grid bar with a forward return (forecast 0 included) with intercept and OLS t; the plain reversal's 720-bar mean absolute 4-bar return includes bar t; the 500-case minimum is applied to the main grid cases.
- Size: unusual move +0.07 % (t 4.52, the cases of one day together: 3844 days) per case over 8 bars, 0.023 of the coin's usual move (3.11 %); normal drift in its direction -0.00 %, total +0.07 %; 85768 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +4.632 (not below 1), 64303 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_hour_run/plans/133-03_thinner-hours-larger-reversal_1h.md`
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-03_thinner-hours-larger-reversal_1h`
Measure: `measure.py`
