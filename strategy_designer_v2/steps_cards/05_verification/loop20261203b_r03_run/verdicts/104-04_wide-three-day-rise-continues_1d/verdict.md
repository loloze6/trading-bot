---
plan: 104-04_wide-three-day-rise-continues_1d
idea: 104-04_wide-three-day-rise-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1430 of 1430; 90 % needed).
Evidence:
- Main measure: slope of excess 5-bar return on forecast (forecast > 0 grid cases): 0.00414197; OLS slope t: 2.7005 (threshold: confirm if slope t >= 2 (with supporting check); reject if slope t <= -2)
- Supporting check: mean excess 5-bar return of the cases, t >= 2: -0.00227562, passed: False
- Counts: grid cases with a positive forecast: 308
- Decided by: Inconclusive rule: the slope's t lies between -2 and 2, or a positive slope's mean-excess check fails, and no reject rule is met.
- Reading: Situation computed as close[t] > close[t-3] inside each window (the first 3 bars of a window, where it cannot be computed, are left out of the check) with the long side; the coin's mean 5-bar return is taken over all non-overlapping grid bars of all its windows; the plan's 'fewer than 30 cases' rule is reported as not observable, per the workflow's minimum-count rule.
- Size: unusual move +0.06 % (t 0.08, the cases of one day together: 283 days) per case over 5 bars, 0.001 of the coin's usual move (11.22 %); normal drift in its direction +0.56 %, total +0.62 %; 411 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.700 (not below 1), 308 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/104-04_wide-three-day-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/104-04_wide-three-day-rise-continues_1d`
Measure: `measure.py`
