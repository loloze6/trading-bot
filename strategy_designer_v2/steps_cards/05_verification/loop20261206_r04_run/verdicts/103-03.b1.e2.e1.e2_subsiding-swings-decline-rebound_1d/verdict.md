---
plan: 103-03.b1.e2.e1.e2_subsiding-swings-decline-rebound_1d
idea: 103-03.b1.e2.e1.e2_subsiding-swings-decline-rebound
fit: adapted
status: mismatch
---
Situation check: 69 % of the active bars are bars of the plan's situation on its side (90 % needed).
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2733 of 2733; 90 % needed).
- Decided by: Only 69.5% of the active bars are bars where the swings are quieter than usual with a long forecast: the config's forecast does not follow the plan's quietness-graded long situation (fewer than 90%).
- Reading: The situation is taken as the coin's 20-day swing below its usual size (current swing over the mean absolute value of its previous 60 recorded raw values, at least 20, below 1; recomputed from closes where the component is not recorded) with a long forecast, the regime left to the regime columns; active bars where the swing ratio cannot be computed are left out.
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/103-03.b1.e2.e1.e2_subsiding-swings-decline-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/103-03.b1.e2.e1.e2_subsiding-swings-decline-rebound_1d`
Measure: `measure.py`
