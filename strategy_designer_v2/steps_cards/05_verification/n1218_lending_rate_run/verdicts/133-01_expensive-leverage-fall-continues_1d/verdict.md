---
plan: 133-01_expensive-leverage-fall-continues_1d
idea: 133-01_expensive-leverage-fall-continues
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-bar move of short cases (fall counted positive): None (threshold: mean > 0 with t >= 2 to confirm; mean < 0 with t <= -2 to reject)
- Supporting check: mean unusual move, larger minus smaller |forecast| half: None, passed: None
- Counts: independent case-days: 0, cases: 0
- Decided by: Fewer than 30 independent case-days, all coins together (0), so the data cannot show the idea.
- Reading: The situation is rebuilt per window from the recorded bitfinex_usd_lending rate (rate x 10 / mean of its up to 90 previous absolute values, at least 22, >= 10) and the 3-bar close return < 0, side short; active bars whose rate history is under 22 values inside the window are left out of the agreement; cases are bars with forecast < 0 at window positions 0, 5, 10, ... with a full 5-bar return inside the window, the drift is each coin's mean 5-bar return on that grid over all its windows, the t sums deviations per UTC day, and the larger-forecast half is |forecast| above the median, the smaller half at or below it.
- Size: no case to measure
Plan: `steps_cards/03_test_plan/n1218_lending_rate_run/plans/133-01_expensive-leverage-fall-continues_1d.md`
Record: `steps_cards/04_backtest/n1218_lending_rate_run/backtests/133-01_expensive-leverage-fall-continues_1d`
Measure: `measure.py`
