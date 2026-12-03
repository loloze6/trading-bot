---
plan: 091-01_down-month-closing-low-rebound_1d
idea: 091-01_down-month-closing-low-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of excess 5-day return on forecast, in-regime grid cases: 0.000511288; OLS slope t, cases of a day summed: 0.97173 (threshold: confirm: slope > 0 with t >= 2 and new-low difference > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean excess 5-day return, new-low minus other in-regime cases: 0.0125453, passed: True
- Counts: in-regime grid cases: 3009, new-low cases: 514, days: 529
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.972 (below 1), 514 cases (30 needed).
- Reading: The 30-day return is recomputed from closes inside each window (recorded regime on a window's first 30 bars); the coin's mean 5-day return is taken over all its non-overlapping grid cases of all windows; the slope's t is a day-clustered (cases of a day summed) OLS t with a G/(G-1) correction; new-low cases are those whose raw low_prox equals 1 within 1e-9; the plan's 'fewer cases' rule is reported as not observable.
- Size: unusual move -0.39 % (t -1.01, the cases of one day together: 1059 days) per case over 5 bars, -0.021 of the coin's usual move (12.57 %); normal drift in its direction +0.58 %, total +0.20 %; 2531 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.972 (below 1), 514 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_lowrebound_run/plans/091-01_down-month-closing-low-rebound_1d.md`
Record: `steps_cards/04_backtest/night11_lowrebound_run/backtests/091-01_down-month-closing-low-rebound_1d`
Measure: `measure.py`
