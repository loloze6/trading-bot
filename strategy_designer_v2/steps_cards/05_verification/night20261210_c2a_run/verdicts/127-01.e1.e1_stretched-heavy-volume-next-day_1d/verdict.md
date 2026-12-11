---
plan: 127-01.e1.e1_stretched-heavy-volume-next-day_1d
idea: 127-01.e1.e1_stretched-heavy-volume-next-day
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (2531 of 2531; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (forecast > 0 bars): 0.000260216; slope t, day-clustered: 0.972417 (threshold: confirm t >= 2, reject t <= -2, on at least 100 cases)
- Supporting check: position-weighted mean next-day excess return: 0.00586471, passed: True
- Counts: cases with a forecast above 0: 2518, days: 1277
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.972 (below 1), 2518 cases (30 needed).
- Reading: Situation check: heavy volume recomputed as volume over its 30-bar mean (current bar included, inside each window; first 29 bars of a window not checkable and left out) above 1, and close above its 20-day mean read from the recorded raw stretch > 0; cases are bars with forecast > 0 and regime_trend 'rising' with a next close in the window; the slope's t uses a day-clustered standard error (score terms summed per UTC day, G/(G-1) correction); the supporting check weights by postRebalance_current_allocation.
- Size: unusual move +0.45 % (t 2.01, the cases of one day together: 851 days) per case over 1 bars, 0.083 of the coin's usual move (5.38 %); normal drift in its direction +0.16 %, total +0.62 %; 1289 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.972 (below 1), 2518 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/127-01.e1.e1_stretched-heavy-volume-next-day_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/127-01.e1.e1_stretched-heavy-volume-next-day_1d`
Measure: `measure.py`
