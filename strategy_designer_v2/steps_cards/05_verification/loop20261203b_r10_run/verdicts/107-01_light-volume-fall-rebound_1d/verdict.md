---
plan: 107-01_light-volume-fall-rebound_1d
idea: 107-01_light-volume-fall-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (628 of 628; 90 % needed).
Evidence:
- Main measure: t of the slope of 5-bar excess return on forecast, mean_reversion cases, clustered by day: 0.000773447; OLS slope t, standard errors clustered by day: 0.895109 (threshold: confirm if t >= 2 (with light-case mean excess > 0); reject if t <= -2)
- Supporting check: mean excess 5-bar return of cases with forecast > 0 is above 0: 0.00460176, passed: True
- Counts: cases in all: 221, cases with forecast > 0: 117, days of cases: 148
- Decided by: The slope's t is between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.895 (below 1), 117 cases (30 needed).
- Reading: Cases are grid bars (positions 0, 5, 10, ... of each window) whose recorded `regime` is 'mean_reversion' and that have a 5-bar forward return inside the window; the coin's mean is over its non-overlapping 5-bar grid returns of all windows; 'the slope's t, by day' is read as the OLS slope's t with standard errors clustered by calendar day (CR1).
- Size: unusual move -0.16 % (t -0.21, the cases of one day together: 205 days) per case over 5 bars, -0.014 of the coin's usual move (11.55 %); normal drift in its direction +0.46 %, total +0.30 %; 238 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.895 (below 1), 117 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/107-01_light-volume-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/107-01_light-volume-fall-rebound_1d`
Measure: `measure.py`
