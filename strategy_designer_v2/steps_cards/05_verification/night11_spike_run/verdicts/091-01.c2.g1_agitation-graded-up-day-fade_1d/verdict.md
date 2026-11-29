---
plan: 091-01.c2.g1_agitation-graded-up-day-fade_1d
idea: 091-01.c2.g1_agitation-graded-up-day-fade
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean drift-adjusted 1-bar give-back on short cases: 0.00320823; t of the mean, same-day cases as one: 1.36559 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: give-back, larger half of |forecast| minus smaller half: -0.00145768, passed: False
- Counts: cases: 876, distinct days: 433
- Decided by: t between -2 and 2, which the plan calls inconclusive.
- Reading: Situation conditions that cannot be computed on a bar (warm-up not recorded: no prior close, <30 or <60 past bars in the window) are not counted against it, the 30-day swing ratio is read from the recorded 'agitation' component (same parameters as the detector's 'vr'), the 1-day rise uses the 30-bar std (ddof 1) including the bar; the t counts same-day cases as one by summing their deviations per day (clustered standard error); the halves of |forecast| are the top and bottom n//2 cases by rank (the middle case dropped if n is odd); the minimum is read as at least 100 cases and at least 60 distinct days.
- Size: unusual move +0.54 % (t 1.94, the cases of one day together: 319 days) per case over 1 bars, 0.108 of the coin's usual move (4.85 %); normal drift in its direction -0.07 %, total +0.46 %; 578 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.366 (not below 1), 876 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/091-01.c2.g1_agitation-graded-up-day-fade_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-01.c2.g1_agitation-graded-up-day-fade_1d`
Measure: `measure.py`
