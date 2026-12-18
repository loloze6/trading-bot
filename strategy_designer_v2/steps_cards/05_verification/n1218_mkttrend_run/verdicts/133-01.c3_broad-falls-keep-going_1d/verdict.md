---
plan: 133-01.c3_broad-falls-keep-going_1d
idea: 133-01.c3_broad-falls-keep-going
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean short-side unusual 5-day move (return minus coin's mean 5-day return, sign flipped): -8.81702e-05; t of the mean over day-summed deviations: -0.0165871 (threshold: confirm: mean > 0 with t >= 2 over >= 30 distinct days; reject: t <= -2 over >= 30 distinct days)
- Supporting check: deeper-half minus shallower-half mean short-side unusual move (split at median forecast): 0.00917933, passed: True
- Counts: distinct days: 362, cases: 2846
- Decided by: The t lies between -2 and 2 (or the mean is not above 0), which the plan rules inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.017 (below 1), 2846 cases (30 needed).
- Reading: Cases are grid bars (positions 0,5,10,... per window) with forecast < 0 and a full 5-bar return in the window; the coin's mean 5-day return is over all its grid bars in all windows; the deeper half is forecast <= median and the shallower half forecast > median; breadth for the situation check is the recorded component value where present, else recomputed from the closes.
- Size: unusual move +0.12 % (t 0.30, the cases of one day together: 553 days) per case over 5 bars, 0.004 of the coin's usual move (12.08 %); normal drift in its direction -0.71 %, total -0.59 %; 4543 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.017 (below 1), 2846 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_mkttrend_run/plans/133-01.c3_broad-falls-keep-going_1d.md`
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c3_broad-falls-keep-going_1d`
Measure: `measure.py`
