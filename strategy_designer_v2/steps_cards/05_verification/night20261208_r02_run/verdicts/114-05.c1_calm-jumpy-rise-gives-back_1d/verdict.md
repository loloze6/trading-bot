---
plan: 114-05.c1_calm-jumpy-rise-gives-back_1d
idea: 114-05.c1_calm-jumpy-rise-gives-back
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (6497 of 6497; 90 % needed).
Evidence:
- Main measure: OLS slope of 14-bar excess return on short size (calm, non-overlapping grid): -0.00203819; OLS slope t, day-clustered: -0.508036 (threshold: confirm: t <= -2 with supporting check passing; reject: t >= +2; else inconclusive; min 100 cases on 60 days)
- Supporting check: mean position-signed excess return (minus y) > 0: 0.00108083, passed: True
- Counts: independent cases: 429, distinct days: 135
- Decided by: The slope's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction +0.508 (below 1), 429 cases (30 needed).
- Reading: Cases are bars at grid positions 0,14,28,... of each window with regime_agitation 'calm', a forecast below 0 and a close 14 bars later in the same window; the coin's mean is over the same grid on all its windows; the slope's t is a day-clustered (cases of a UTC day summed) sandwich standard error with G/(G-1) correction; the minimum counts make the status 'not observable'.
- Size: unusual move +0.72 % (t 0.79, the cases of one day together: 382 days) per case over 14 bars, 0.043 of the coin's usual move (19.53 %); normal drift in its direction -1.81 %, total -1.09 %; 560 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.508 (below 1), 429 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-05.c1_calm-jumpy-rise-gives-back_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-05.c1_calm-jumpy-rise-gives-back_1d`
Measure: `measure.py`
