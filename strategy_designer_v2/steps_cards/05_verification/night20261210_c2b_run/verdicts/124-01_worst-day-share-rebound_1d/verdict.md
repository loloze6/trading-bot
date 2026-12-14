---
plan: 124-01_worst-day-share-rebound_1d
idea: 124-01_worst-day-share-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1416 of 1416; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar excess return over holding on the forecast: -0.00104563; OLS slope t: -1.15221 (threshold: slope t of 2 or more confirms (with weighted excess above 0), -2 or less rejects, on at least 100 independent cases)
- Supporting check: forecast-weighted mean 5-bar excess return above 0: 0.00451177, passed: True
- Counts: independent cases: 279
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.152 (below 1), 279 cases (30 needed).
- Reading: Situation bars are those where the raw burst_share value is above 0 (10-day close fell), falling back to close[t] < close[t-10] inside the window when the raw value is not recorded, expected side long; the criterion pools all coins and windows, uses grid positions 0,5,10,... from each window's first row with the 5-bar return inside the window, holding as each coin's mean 5-bar return on that grid over all its windows, and counts each kept grid bar as one independent case.
- Size: unusual move +0.43 % (t 0.70, the cases of one day together: 266 days) per case over 5 bars, 0.035 of the coin's usual move (11.59 %); normal drift in its direction +0.38 %, total +0.81 %; 359 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.152 (below 1), 279 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/124-01_worst-day-share-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/124-01_worst-day-share-rebound_1d`
Measure: `measure.py`
