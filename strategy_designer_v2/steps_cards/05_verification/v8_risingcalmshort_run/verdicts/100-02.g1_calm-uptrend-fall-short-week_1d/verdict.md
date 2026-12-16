---
plan: 100-02.g1_calm-uptrend-fall-short-week_1d
idea: 100-02.g1_calm-uptrend-fall-short-week
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1387 of 1387; 90 % needed).
Evidence:
- Main measure: t of the slope of short-side excess 5-bar return on |forecast| (cases per day summed): 0.000932042; slope t (SE clustered by day): 0.976044 (threshold: confirm: t >= 2 with mean excess > 0; reject: t <= -2)
- Supporting check: mean short-side excess 5-bar return over all cases: 0.00172785, passed: True
- Counts: independent case-days: 360, cases: 549
- Decided by: The slope's t is between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.976 (below 1), 360 cases (30 needed).
- Reading: A case is the first short bet (forecast falling >= 2 points below its least-short level since the last bet) in each 5-bar grid cell from each window's first row, with a full 5-bar return inside the window; the drift is the coin's mean 5-bar return on that grid over all its windows; 'cases on the same day summed into one' is read as an OLS slope with its standard error clustered by calendar day (score contributions summed per day, CR1), and the 30 case-days minimum, when unmet, gives 'not observable' as the workflow requires.
- Size: unusual move +0.17 % (t 0.29, the cases of one day together: 360 days) per case over 5 bars, 0.019 of the coin's usual move (11.92 %); normal drift in its direction -0.72 %, total -0.54 %; 549 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.976 (below 1), 360 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/100-02.g1_calm-uptrend-fall-short-week_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/100-02.g1_calm-uptrend-fall-short-week_1d`
Measure: `measure.py`
