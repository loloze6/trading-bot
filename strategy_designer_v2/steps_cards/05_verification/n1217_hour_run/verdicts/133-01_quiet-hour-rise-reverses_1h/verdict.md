---
plan: 133-01_quiet-hour-rise-reverses_1h
idea: 133-01_quiet-hour-rise-reverses
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 8-bar move of short bets, in the short direction, before costs: -0.000305082; t of the mean, cases summed per day: -0.985197 (threshold: confirm: mean > 0 with t >= 2 and larger-|forecast| half above smaller half; reject: mean < 0 with t <= -2)
- Supporting check: larger-|forecast| half mean minus smaller half mean: -0.000535132, passed: False
- Counts: distinct days with cases: 3536, cases: 34709, larger half cases: 17354, smaller half cases: 17355
- Decided by: The t lies between -2 and 2, meeting neither the confirm nor the reject rule. No effect (common/verdicts.md): t in the idea's direction -0.985 (below 1), 3536 cases (30 needed).
- Reading: Busy hours are read from the detector's `regime` column (mean_reversion) because the detector's component is not recorded, the quiet-hour rise is raw quiet_rise > 0; a case is the first short bet (rise of the short forecast of >= 2 points from its low since the last bet) in each 8-bar grid cell of a window, t is the mean over a standard error with the cases' deviations summed per UTC day (clustered by day), the halves are |forecast| above the median vs at or below it, and the plan's 'fewer than 100 days' rule is reported as not observable.
- Size: unusual move -0.03 % (t -0.99, the cases of one day together: 3536 days) per case over 8 bars, -0.010 of the coin's usual move (3.11 %); normal drift in its direction -0.05 %, total -0.08 %; 34709 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.985 (below 1), 3536 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_hour_run/plans/133-01_quiet-hour-rise-reverses_1h.md`
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-01_quiet-hour-rise-reverses_1h`
Measure: `measure.py`
