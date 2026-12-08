---
plan: 114-04_many-down-days-continue_1d
idea: 114-04_many-down-days-continue
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess short 14-bar return on grid cases (forecast < 0): 0.0147747; t of the mean, cases of one day summed: 1.28356 (threshold: above 0 with t >= 2 (confirm); below 0 with t <= -2 (reject))
- Supporting check: WLS slope of excess short return on |forecast|: 0.00576771, passed: True
- Counts: distinct days with a case: 207, cases: 1105
- Decided by: t lies between -2 and 2, so neither the confirm nor the reject rule is met.
- Reading: Situation is a negative 28-bar close-to-close return inside the window (short side), falling back on the recorded loss_spread raw value being negative for the first 28 bars of a window; the WLS weights each case by 1 / (number of cases on its day) so each day counts once, the day-clustered t uses the D/(D-1) correction, and the plan's minimum of 30 distinct days is applied as a minimum count (not observable).
- Size: unusual move +0.71 % (t 0.61, the cases of one day together: 600 days) per case over 14 bars, 0.043 of the coin's usual move (20.26 %); normal drift in its direction -2.44 %, total -1.73 %; 968 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.284 (not below 1), 207 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-04_many-down-days-continue_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-04_many-down-days-continue_1d`
Measure: `measure.py`
