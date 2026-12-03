---
plan: 063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most_1d
idea: 063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2984 of 2984; 90 % needed).
Evidence:
- Main measure: OLS slope of forward 10-bar return minus the coin's normal drift on the forecast: 0.000566724; slope t (day-clustered OLS): 0.297175 (threshold: confirm if slope > 0 with t >= 2; reject if slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: independent grid cases (days) inside the regime: 130, grid cases (coin-days) inside the regime: 284
- Decided by: The slope has |t| < 2 (t = 0.30) over 130 days. No effect (common/verdicts.md): t in the idea's direction +0.297 (below 1), 130 cases (30 needed).
- Reading: Regime bars are regime_trend == 'rising' and regime_agitation == 'calm' at the grid bar; the drift is the coin's mean 10-bar return on the grid of all its windows; the slope is a pooled OLS (with intercept) of excess return on forecast over all regime grid cases, its t uses day-clustered (CR1) standard errors so cases of the same day are taken together.
- Size: unusual move -1.52 % (t -1.12, the cases of one day together: 156 days) per case over 10 bars, -0.097 of the coin's usual move (14.09 %); normal drift in its direction +1.09 %, total -0.43 %; 198 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.297 (below 1), 130 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most_1d`
Measure: `measure.py`
