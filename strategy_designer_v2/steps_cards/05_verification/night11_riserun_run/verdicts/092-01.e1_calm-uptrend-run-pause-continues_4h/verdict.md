---
plan: 092-01.e1_calm-uptrend-run-pause-continues_4h
idea: 092-01.e1_calm-uptrend-run-pause-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 18-bar move per long case, before costs: 0.00283575; t of the mean, cases of one day pooled: 0.98338 (threshold: confirm: mean > 0 with t >= 2; reject: t <= -2)
- Supporting check: mean unusual move, longer-run half minus shorter-run half (Welch t 2.249): 0.00949888, passed: True
- Counts: cases: 1324, distinct days: 665
- Decided by: Inconclusive: the main t lies between -2 and 2 and no reject rule is met. No effect (common/verdicts.md): t in the idea's direction +0.983 (below 1), 1324 cases (30 needed).
- Reading: Cases are the first long bet (forecast rise >= 2 from its lowest long level since the last bet) in each 18-bar grid cell of a window, whose 18-bar return stays inside the window; the longer-run half is run_len strictly above the median and the shorter-run half at or below it; the day-pooled t sums deviations from the mean per UTC day of the signal bar with a D/(D-1) correction.
- Size: unusual move +0.28 % (t 0.98, the cases of one day together: 665 days) per case over 18 bars, 0.032 of the coin's usual move (8.07 %); normal drift in its direction +0.52 %, total +0.80 %; 1324 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.983 (below 1), 1324 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1_calm-uptrend-run-pause-continues_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/092-01.e1_calm-uptrend-run-pause-continues_4h`
Measure: `measure.py`
