---
plan: 091-02.c1_falling-market-spike-continues-day-two_1d
idea: 091-02.c1_falling-market-spike-continues-day-two
fit: exact
status: mismatch
---
Situation check: 0 % of the active bars are bars of the plan's situation on its side (90 % needed).
- Decided by: the plan's situation is a long after a lagged one-day rise in a falling market, but the config clips the component at max 0 (short only) after clipping at min 0, so the forecast is never positive and no bar is active on the expected long side
- Reading: Situation = lagged raw component > 0 and 60-bar close return < -10 % (detector regime where 60 bars of history are missing), expected side long; with no active bar the agreement is 0.
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/091-02.c1_falling-market-spike-continues-day-two_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-02.c1_falling-market-spike-continues-day-two_1d`
Measure: `measure.py`
