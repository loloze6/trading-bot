---
plan: 133-02.g2.d2.g1_quiet-small-trade-rise-fades_1d
idea: 133-02.g2.d2.g1_quiet-small-trade-rise-fades
fit: exact
status: mismatch
---
Situation check: 88 % of the active bars are bars of the plan's situation on its side (90 % needed).
- Decided by: Fewer than 90% of active bars are short bars of the plan's situation (3-day rise, 3-day trade size below its 30-day norm, trade count at or under its prior 30-day mean 3 bars running).
- Reading: Situation check uses the recorded shortfall raw value (recomputed from volume/trade_count where missing), a trade-count ratio against the prior 30-bar mean, and leaves out of its denominator active bars whose history inside the window is too short to compute it; a short bet is a rise in short forecast size of at least 2 from its lowest size since the last bet (from 0 after a flat or long), the first bet in each 10-bar grid cell from each window's first row is the case, the day-clustered t uses deviations summed per UTC day with a G/(G-1) correction, and the median split puts cases with |forecast| above the median in the larger half (at or below in the smaller, switching to at-or-above when none is above).
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-02.g2.d2.g1_quiet-small-trade-rise-fades_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-02.g2.d2.g1_quiet-small-trade-rise-fades_1d`
Measure: `measure.py`
