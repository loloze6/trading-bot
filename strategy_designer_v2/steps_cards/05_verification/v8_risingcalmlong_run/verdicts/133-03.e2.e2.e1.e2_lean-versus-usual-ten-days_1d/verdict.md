---
plan: 133-03.e2.e2.e1.e2_lean-versus-usual-ten-days_1d
idea: 133-03.e2.e2.e1.e2_lean-versus-usual-ten-days
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1474 of 1474; 90 % needed).
Evidence:
- Main measure: slope of drift-removed 10-bar return on forecast (in-regime grid bars): 0.00579764; slope t (day-clustered): 2.83707 (threshold: confirm: t >= 2 with supporting mean > 0; reject: t <= -2)
- Supporting check: mean drift-removed 10-bar return on grid bars with forecast > 0: 0.0409057, passed: True
- Counts: in-regime grid bars: 301, grid bars with forecast above 0: 156, days of the in-regime grid bars: 132
- Decided by: Confirm rule: the slope's t is 2 or more and the supporting check's mean is above 0.
- Reading: In-regime = regime_trend 'rising' and regime_agitation 'calm' on the grid bar; grid = positions 0,10,20,... per window with a full 10-bar forward return; coin drift = mean of its grid 10-bar returns over all its windows; 'cases of the same day summed into one' read as pooled OLS slope with its standard error from per-day summed scores (day-clustered, CR1); the plan's 'fewer cases -> inconclusive' is reported as 'not observable'.
- Size: unusual move +5.43 % (t 2.98, the cases of one day together: 157 days) per case over 10 bars, 0.305 of the coin's usual move (17.10 %); normal drift in its direction +1.80 %, total +7.23 %; 197 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (57 cases, 57 days)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03.e2.e2.e1.e2_lean-versus-usual-ten-days_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e2.e2.e1.e2_lean-versus-usual-ten-days_1d`
Measure: `measure.py`
