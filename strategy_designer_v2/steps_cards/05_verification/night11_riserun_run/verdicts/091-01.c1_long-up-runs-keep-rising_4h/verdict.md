---
plan: 091-01.c1_long-up-runs-keep-rising_4h
idea: 091-01.c1_long-up-runs-keep-rising
fit: exact
status: mismatch
---
Situation check: 0 % of the active bars are bars of the plan's situation on its side (90 % needed).
- Decided by: The plan expects long bets on the down bar ending an up run in a falling market, but the config caps every component at 0 (short only), so the forecast is never non-zero and no long bet on the plan's situation is ever taken.
- Reading: With no active bar the agreement is taken as 0, so the test does not match its plan.
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/091-01.c1_long-up-runs-keep-rising_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-01.c1_long-up-runs-keep-rising_4h`
Measure: `measure.py`
