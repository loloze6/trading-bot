---
plan: 133-06.c2_squeeze-rise-in-falling-markets_1d
idea: 133-06.c2_squeeze-rise-in-falling-markets
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (2382 of 2382; 90 % needed).
Evidence:
- Main measure: mean 3-bar excess return of forecast>0 cases (non-overlapping grid), before costs: 0.00014829; t of the mean, grouped by day: 0.0310439 (threshold: confirm: t >= 2 with slope > 0; reject: t <= -2; else inconclusive; at least 30 cases on 30 distinct days)
- Supporting check: OLS slope of excess return on forecast: -3.68327e-05, passed: False
- Counts: cases: 822, distinct days: 301
- Decided by: The t of the mean excess return lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.031 (below 1), 822 cases (30 needed).
- Reading: Active bars whose 1-day return or funding gap cannot be computed (a window's first bar, or no funding history) are left out of the agreement share; the coin's mean 3-bar return is taken over every bar of its non-overlapping 3-bar grids in all its windows; the t grouped by day is the cluster-by-day t (deviations summed per day, G/(G-1) correction); the plan's 'fewer than 30 cases or 30 days' is reported as 'not observable' per the workflow's rule; the slope is an OLS slope of excess return on forecast.
- Size: unusual move -0.20 % (t -0.56, the cases of one day together: 616 days) per case over 3 bars, -0.020 of the coin's usual move (9.03 %); normal drift in its direction +0.25 %, total +0.05 %; 1370 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.031 (below 1), 822 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_funding_run/plans/133-06.c2_squeeze-rise-in-falling-markets_1d.md`
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-06.c2_squeeze-rise-in-falling-markets_1d`
Measure: `measure.py`
