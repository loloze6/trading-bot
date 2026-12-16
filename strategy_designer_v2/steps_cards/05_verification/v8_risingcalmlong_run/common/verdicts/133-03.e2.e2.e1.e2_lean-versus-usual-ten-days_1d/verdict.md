---
plan: 133-03.e2.e2.e1.e2_lean-versus-usual-ten-days_1d
idea: 133-03.e2.e2.e1.e2_lean-versus-usual-ten-days
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2347 of 2347; 90 % needed).
Evidence:
- Main measure: slope of drift-removed 10-bar return on forecast (in-regime grid bars): 0.00378817; slope t (day-clustered): 2.62997 (threshold: confirm: t >= 2 with supporting mean > 0; reject: t <= -2)
- Supporting check: mean drift-removed 10-bar return on grid bars with forecast > 0: 0.0240095, passed: True
- Counts: in-regime grid bars: 482, grid bars with forecast above 0: 249, days of the in-regime grid bars: 167
- Decided by: Confirm rule: the slope's t is 2 or more and the supporting check's mean is above 0.
- Reading: In-regime = regime_trend 'rising' and regime_agitation 'calm' on the grid bar; grid = positions 0,10,20,... per window with a full 10-bar forward return; coin drift = mean of its grid 10-bar returns over all its windows; 'cases of the same day summed into one' read as pooled OLS slope with its standard error from per-day summed scores (day-clustered, CR1); the plan's 'fewer cases -> inconclusive' is reported as 'not observable'.
- Size: unusual move +3.17 % (t 2.53, the cases of one day together: 241 days) per case over 10 bars, 0.181 of the coin's usual move (16.68 %); normal drift in its direction +1.44 %, total +4.61 %; 321 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03.e2.e2.e1.e2_lean-versus-usual-ten-days_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/common/backtests/133-03.e2.e2.e1.e2_lean-versus-usual-ten-days_1d`
Measure: `measure.py`
