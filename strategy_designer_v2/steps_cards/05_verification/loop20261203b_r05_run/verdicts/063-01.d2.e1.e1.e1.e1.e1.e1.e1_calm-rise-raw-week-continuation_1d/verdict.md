---
plan: 063-01.d2.e1.e1.e1.e1.e1.e1.e1_calm-rise-raw-week-continuation_1d
idea: 063-01.d2.e1.e1.e1.e1.e1.e1.e1_calm-rise-raw-week-continuation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3006 of 3006; 90 % needed).
Evidence:
- Main measure: slope of 10-bar forward excess return (minus coin drift) on forecast, rising-calm grid bars: 0.00086926; day-clustered OLS slope t: 0.752973 (threshold: confirm: slope > 0 with t >= 2 (and top-minus-bottom third > 0); reject: slope < 0 with t <= -2)
- Supporting check: top third minus bottom third of forecast: mean excess 10-bar return: 0.00985446, passed: True
- Counts: grid cases: 287, distinct days: 132
- Decided by: Inconclusive rule: the slope's t is between -2 and 2 (or could not be computed). No effect (common/verdicts.md): t in the idea's direction +0.753 (below 1), 287 cases (30 needed).
- Reading: Cases are every rising-calm bar (regime_trend 'rising', regime_agitation 'calm') on each window's 10-bar grid with a full 10-bar forward return, forecast 0 included; drift is the coin's mean 10-bar grid return over all its windows and bars; the slope is from OLS with intercept and day-clustered standard errors (CR1 small-sample correction); the thirds are the floor(n/3) lowest and highest forecasts after a stable sort.
- Size: unusual move -0.43 % (t -0.44, the cases of one day together: 238 days) per case over 10 bars, -0.037 of the coin's usual move (14.09 %); normal drift in its direction +0.03 %, total -0.40 %; 332 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.753 (below 1), 287 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e1.e1.e1.e1_calm-rise-raw-week-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e1.e1.e1.e1_calm-rise-raw-week-continuation_1d`
Measure: `measure.py`
