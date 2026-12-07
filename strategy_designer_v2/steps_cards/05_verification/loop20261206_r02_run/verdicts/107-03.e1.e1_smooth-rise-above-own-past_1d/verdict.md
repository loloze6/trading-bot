---
plan: 107-03.e1.e1_smooth-rise-above-own-past_1d
idea: 107-03.e1.e1_smooth-rise-above-own-past
fit: exact
status: mismatch
---
Situation check: 28 % of the active bars are bars of the plan's situation on its side (90 % needed).
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3175 of 3175; 90 % needed).
- Decided by: Only 28.3% of the 3175 bars with a non-zero forecast are long bars where the measure stands above its two-month usual level (s > 10); the config's forecast is positive where the Fidelity's situation does not hold (e.g. the -10 offset is clipped to 0).
- Reading: Situation = steady_climb's standardised value s > 10 (above its 60-bar mean size), long side, read from its post_pipeline_value (= max(s,10)) and rebuilt from last_history_value where that is missing.
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-03.e1.e1_smooth-rise-above-own-past_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-03.e1.e1_smooth-rise-above-own-past_1d`
Measure: `measure.py`
