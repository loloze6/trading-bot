---
plan: 105-01_range-bottom-close-rebound_1d
idea: 105-01_range-bottom-close-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1210 of 1210; 90 % needed).
Evidence:
- Main measure: slope of excess 3-bar return on negated raw range position (in-regime grid): 0.000376478; slope t, SE clustered by day: 0.961175 (threshold: slope t >= 2 (with supporting mean > 0) confirms; t <= -2 rejects)
- Supporting check: mean excess 3-bar return of grid cases with forecast > 0 above 0: 0.000897089, passed: True
- Counts: grid cases: 707, grid cases with forecast > 0: 396
- Decided by: Inconclusive rule: the slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.961 (below 1), 396 cases (30 needed).
- Reading: Situation = recorded raw range_pos < 0 (recomputed from prices where not recorded) with forecast > 0; in-regime = regime_trend 'choppy' and regime_agitation 'agitated' on the grid bar; coin mean 3-bar return taken over the same non-overlapping grid of all its bars in all windows; clustered SE by UTC day with the usual G/(G-1)*(N-1)/(N-K) small-sample factor; plan's minimum counts treated as 'not observable'.
- Size: unusual move +0.36 % (t 0.57, the cases of one day together: 229 days) per case over 3 bars, 0.057 of the coin's usual move (8.52 %); normal drift in its direction +0.49 %, total +0.85 %; 300 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.961 (below 1), 396 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/105-01_range-bottom-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/105-01_range-bottom-close-rebound_1d`
Measure: `measure.py`
