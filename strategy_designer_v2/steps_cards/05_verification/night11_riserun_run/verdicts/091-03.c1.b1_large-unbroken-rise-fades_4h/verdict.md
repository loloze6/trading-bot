---
plan: 091-03.c1.b1_large-unbroken-rise-fades_4h
idea: 091-03.c1.b1_large-unbroken-rise-fades
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of the 6-bar unusual move (short direction) on the case's absolute forecast: -9.64762e-05; OLS slope t, cases of one day clustered: -0.84203 (threshold: slope t >= 2 confirms (with mean unusual move > 0); slope t <= -2 rejects)
- Supporting check: mean unusual move over all cases, short direction, above 0: 0.00146889, passed: True
- Counts: cases: 7120, distinct days: 2064
- Decided by: the slope's |t| is below 2, which is inconclusive (mean unusual move t = 1.345) No effect (common/verdicts.md): t in the idea's direction -0.842 (below 1), 7120 cases (30 needed).
- Reading: a case is the first bet (a fall of the forecast of at least 2 points below its least negative level since the last bet, from 0 after a flat) in each 6-bar grid cell counted from each window's first row, with its 6-bar return inside the window; the slope is an OLS fit with an intercept and a day-clustered standard error, days being the signal bar's UTC date; the plan's 'fewer cases' rule is reported as not observable per the workflow, and a reject rule is checked before the confirm rule.
- Size: unusual move +0.15 % (t 1.35, the cases of one day together: 2064 days) per case over 6 bars, 0.020 of the coin's usual move (5.34 %); normal drift in its direction -0.28 %, total -0.13 %; 7120 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.842 (below 1), 7120 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/091-03.c1.b1_large-unbroken-rise-fades_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-03.c1.b1_large-unbroken-rise-fades_4h`
Measure: `measure.py`
