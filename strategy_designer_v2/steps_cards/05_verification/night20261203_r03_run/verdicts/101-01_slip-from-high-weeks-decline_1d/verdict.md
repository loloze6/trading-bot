---
plan: 101-01_slip-from-high-weeks-decline_1d
idea: 101-01_slip-from-high-weeks-decline
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2498 of 2498; 90 % needed).
Evidence:
- Main measure: slope of drift-adjusted 20-bar return on abs(forecast): -0.0112635; OLS slope t, day-clustered: -1.33176 (threshold: confirm: slope < 0 with t <= -2 (and supporting mean < 0); reject: slope > 0 with t >= +2)
- Supporting check: mean drift-adjusted 20-bar return of cases with forecast <= -10: -0.0207105, passed: True
- Counts: cases: 124, distinct days: 56, supporting cases (forecast <= -10): 74
- Decided by: The slope's t lies between -2 and +2, which the plan rules inconclusive.
- Reading: Cases are grid bars (positions 0, 20, 40, ... of each window) with forecast < 0 and a 20-bar forward return inside the window, with no extra regime filter; the drift is the coin's mean grid 20-bar return over all its windows; 'cases of one day pooled' is read as an OLS slope with standard errors clustered by UTC day; the plan's minimum counts unmet give 'not observable' as the workflow requires.
- Size: unusual move -1.49 % (t -0.50, the cases of one day together: 129 days) per case over 20 bars, 0.028 of the coin's usual move (21.32 %); normal drift in its direction -2.94 %, total -4.43 %; 175 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.332 (not below 1), 74 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/101-01_slip-from-high-weeks-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/101-01_slip-from-high-weeks-decline_1d`
Measure: `measure.py`
