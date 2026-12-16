---
plan: 133-01.e2.e1_quietest-coins-rise-most_1d
idea: 133-01.e2.e1_quietest-coins-rise-most
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2341 of 2341; 90 % needed).
Evidence:
- Main measure: t of OLS slope of 20-bar excess return on forecast, pooled, rising calm grid cases: -0.00285832; OLS slope t: -0.461913 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; at least 100 grid cases in regime and 30 with forecast > 0)
- Supporting check: none
- Counts: grid cases in the regime: 135, cases with a forecast above 0: 112
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.462 (below 1), 112 cases (30 needed).
- Reading: Cases are grid bars (positions 0, 20, 40, ... of each window) with regime_trend 'rising' and regime_agitation 'calm' and a 20-bar forward return inside the window; holding is the coin's mean 20-bar return on that grid over all its windows regardless of regime; the t is the ordinary OLS slope t (n-2 dof); the situation check uses the raw centred ratio < 0 with a positive forecast, the regime left to the regime columns.
- Size: unusual move +2.46 % (t 0.80, the cases of one day together: 103 days) per case over 20 bars, 0.058 of the coin's usual move (25.43 %); normal drift in its direction +3.30 %, total +5.76 %; 124 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.462 (below 1), 112 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-01.e2.e1_quietest-coins-rise-most_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-01.e2.e1_quietest-coins-rise-most_1d`
Measure: `measure.py`
