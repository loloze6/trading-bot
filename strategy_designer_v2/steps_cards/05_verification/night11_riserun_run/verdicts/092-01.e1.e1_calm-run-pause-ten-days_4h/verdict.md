---
plan: 092-01.e1.e1_calm-run-pause-ten-days_4h
idea: 092-01.e1.e1_calm-run-pause-ten-days
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 60-bar move per case, long side (return minus coin's normal 60-bar drift): 0.00499126; t of the mean, cases grouped by day: 0.637824 (threshold: mean > 0 with day-grouped t >= 2 to confirm; mean < 0 with t <= -2 to reject)
- Supporting check: mean unusual move of runs >= median run length minus that of shorter runs > 0: 0.0174286, passed: True
- Counts: distinct days with cases: 297, cases: 526
- Decided by: t between -2 and 2: neither the confirm nor the reject rule is met. No effect (common/verdicts.md): t in the idea's direction +0.638 (below 1), 297 cases (30 needed).
- Reading: Situation = down close after an up run of >=1 bars recomputed from prices on bars the detector labels 'trending' (its profile vetoes give 'chop'), side long; cases = forecast rises of >= 2 points from the lowest long level since the last bet (reset at flat), first case per 60-bar grid cell of each window, needing close 60 bars later in the same window; drift = mean of non-overlapping 60-bar grid returns over all the coin's windows; run length = last_history_value at the case bar (price recount if missing); 'runs at or above the median' uses the median over all cases.
- Size: unusual move +0.50 % (t 0.64, the cases of one day together: 297 days) per case over 60 bars, 0.046 of the coin's usual move (14.07 %); normal drift in its direction +1.63 %, total +2.13 %; 526 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.638 (below 1), 297 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/092-01.e1.e1_calm-run-pause-ten-days_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/092-01.e1.e1_calm-run-pause-ten-days_4h`
Measure: `measure.py`
