---
plan: 114-03_sharp-break-young-rebound_1d
idea: 114-03_sharp-break-young-rebound
fit: adapted
status: mismatch
---
Situation check: 25 % of the active bars are bars of the plan's situation on its side (90 % needed).
Regime check (code, the record's columns): 100 % of the active bars are in falling (10940 of 10940; 90 % needed).
- Decided by: Fewer than 90% of the bars with a non-zero forecast are long bars of a falling state (closes under the 200-day SMA for 20+ bars) with a 30-day fall, which the Fidelity's outcome (a rise) requires; the config's forecast goes short or trades outside it.
- Reading: Situation taken as age component raw value <= -20 and a negative 30-day return (graded depth, no threshold), expected side long from the outcome 'the coin rises'.
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-03_sharp-break-young-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03_sharp-break-young-rebound_1d`
Measure: `measure.py`
