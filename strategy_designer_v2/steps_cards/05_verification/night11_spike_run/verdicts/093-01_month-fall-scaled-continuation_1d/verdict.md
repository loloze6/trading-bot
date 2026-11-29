---
plan: 093-01_month-fall-scaled-continuation_1d
idea: 093-01_month-fall-scaled-continuation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of excess 3-bar forward return on forecast (grid bars with forecast < 0, pooled): -0.000187139; OLS slope t: -0.991723 (threshold: slope t >= +2 confirms (with mean excess < 0); t <= -2 rejects; at least 300 grid cases)
- Supporting check: mean excess 3-bar return on the same grid bars below 0: -0.00341019, passed: True
- Counts: grid cases with forecast < 0: 5109
- Decided by: The slope's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction -0.992 (below 1), 5109 cases (30 needed).
- Reading: The coin's mean 3-bar return is taken over the non-overlapping 3-bar grid of all its windows, the slope t is the ordinary OLS t with one pooled regression, and the plan's 'fewer than 300 cases' is reported as 'not observable' per the workflow's minimum-count rule.
- Size: unusual move +0.02 % (t 0.08, the cases of one day together: 1267 days) per case over 3 bars, -0.004 of the coin's usual move (9.13 %); normal drift in its direction -0.28 %, total -0.26 %; 3200 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.992 (below 1), 5109 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/093-01_month-fall-scaled-continuation_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/093-01_month-fall-scaled-continuation_1d`
Measure: `measure.py`
