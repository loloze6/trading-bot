---
plan: 091-01_up-run-length-reverses-falling_4h
idea: 091-01_up-run-length-reverses-falling
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of 18-bar return minus drift on ended run length: 0.0016359; day-clustered OLS slope t: 1.24734 (threshold: slope t <= -2 confirms (with supporting check), t >= +2 rejects)
- Supporting check: mean unusual move in short direction, day-clustered t >= 2: 1.26113, passed: False
- Counts: cases: 2956, distinct days: 1067
- Decided by: The slope's |t| is below 2 (or not computable), meeting neither confirm nor reject (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -1.247 (below 1), 2956 cases (30 needed).
- Reading: Falling profile taken as 360-bar close change below -10 % (detector's regime used where 360 bars are not in the window); a case is the first short bet (forecast magnitude rise >= 2 points) in each 18-bar grid cell with a full 18-bar return in its window; day-clustered t uses CR1 sandwich errors by UTC day of the signal bar; fewer than 100 cases or 60 days gives 'not observable'.
- Size: unusual move +0.34 % (t 1.26, the cases of one day together: 1067 days) per case over 18 bars, 0.032 of the coin's usual move (9.40 %); normal drift in its direction -0.74 %, total -0.40 %; 2956 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.247 (below 1), 2956 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/091-01_up-run-length-reverses-falling_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-01_up-run-length-reverses-falling_4h`
Measure: `measure.py`
