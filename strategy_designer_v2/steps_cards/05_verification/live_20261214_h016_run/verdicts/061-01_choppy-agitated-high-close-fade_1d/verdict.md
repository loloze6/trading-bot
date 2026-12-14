---
plan: 061-01_choppy-agitated-high-close-fade_1d
idea: 061-01_choppy-agitated-high-close-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1707 of 1707; 90 % needed).
Evidence:
- Main measure: t of the slope of 2-bar excess return on |forecast|: -0.26822; day-clustered OLS slope t: -0.26822 (threshold: confirm if t <= -2 (with top third mean excess < 0); reject if t >= +2)
- Supporting check: mean excess 2-bar return of the top third of |forecast|: 0.000398959, passed: False
- Counts: independent cases: 845, days: 514, top third cases: 282
- Decided by: The slope's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction +0.268 (below 1), 282 cases (30 needed).
- Reading: The situation is a close above the day's low (raw close location > 0, recomputed from prices where not recorded) with a short forecast; 'cases of one day summed' is read as an OLS slope of excess return on |forecast| with standard errors clustered by UTC day (deviations summed per day); the coin's mean 2-bar return is the mean over its non-overlapping grid returns in all windows; the top third is the ceil(n/3) cases with the largest |forecast| (stable sort); the plan's 100-case minimum is read as the number of grid cases and, per the workflow, its failure gives 'not observable'.
- Size: unusual move -0.15 % (t -0.48, the cases of one day together: 469 days) per case over 2 bars, -0.022 of the coin's usual move (7.30 %); normal drift in its direction -0.30 %, total -0.45 %; 662 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.268 (below 1), 282 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/061-01_choppy-agitated-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/061-01_choppy-agitated-high-close-fade_1d`
Measure: `measure.py`
