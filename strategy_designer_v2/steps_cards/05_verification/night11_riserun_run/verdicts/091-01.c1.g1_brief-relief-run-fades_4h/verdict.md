---
plan: 091-01.c1.g1_brief-relief-run-fades_4h
idea: 091-01.c1.g1_brief-relief-run-fades
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 18-bar move in the short direction per case: 0.00254188; t of the mean, cases of a day taken together: 0.866439 (threshold: confirm: mean > 0 with day-clustered t >= 2 (and brief-minus-long difference > 0); reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move, runs <= 2 minus runs 3-4 (Welch t): 0.0111828, passed: True
- Counts: cases: 1227, distinct days: 655, cases after runs of 1-2 bars: 850, cases after runs of 3-4 bars: 290
- Decided by: Inconclusive: the main t is between -2 and 2 (or not computable) and no reject rule is met. No effect (common/verdicts.md): t in the idea's direction +0.866 (below 1), 290 cases (30 needed).
- Reading: A case is a short bet (forecast magnitude rising by >= 2 from its lowest level since the last bet), the first one per 18-bar grid cell of each window; the day-clustered t sums deviations per UTC day of the signal bar with a D/(D-1) correction; groups use run.last_history_value at the signal bar (<= 2 versus 3-4); minimum counts not reached give 'not observable'.
- Size: unusual move +0.25 % (t 0.87, the cases of one day together: 655 days) per case over 18 bars, 0.027 of the coin's usual move (8.07 %); normal drift in its direction -0.54 %, total -0.28 %; 1227 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.866 (below 1), 290 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/091-01.c1.g1_brief-relief-run-fades_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-01.c1.g1_brief-relief-run-fades_4h`
Measure: `measure.py`
