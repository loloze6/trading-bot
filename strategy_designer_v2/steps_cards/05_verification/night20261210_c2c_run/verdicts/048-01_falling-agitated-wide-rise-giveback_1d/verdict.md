---
plan: 048-01_falling-agitated-wide-rise-giveback_1d
idea: 048-01_falling-agitated-wide-rise-giveback
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1298 of 1298; 90 % needed).
Evidence:
- Main measure: mean of position x (next-day return - coin mean daily return) over regime short cases, day-summed: 0.000981366; t of the mean over case days: 0.374704 (threshold: t >= 2 confirms (with negative slope); t <= -2 rejects; otherwise inconclusive; at least 30 case days)
- Supporting check: slope of (next-day return - coin mean) on |forecast| over cases: -0.000228361, passed: True
- Counts: case days: 541, cases: 1292
- Decided by: The main measure's t is between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.375 (below 1), 541 cases (30 needed).
- Reading: Cases are bars with regime_trend 'falling' and regime_agitation 'agitated' and forecast below 0 that have a next close in the same window; the coin's mean daily return is the mean of all its in-window next-day returns over all windows; case days are UTC calendar days with values summed across coins; the supporting regression is run per case (not per day); fewer than 30 case days is reported as 'not observable' per the workflow's minimum-count rule.
- Size: unusual move +0.09 % (t 0.35, the cases of one day together: 395 days) per case over 1 bars, 0.019 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.02 %; 820 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.375 (below 1), 541 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/048-01_falling-agitated-wide-rise-giveback_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/048-01_falling-agitated-wide-rise-giveback_1d`
Measure: `measure.py`
