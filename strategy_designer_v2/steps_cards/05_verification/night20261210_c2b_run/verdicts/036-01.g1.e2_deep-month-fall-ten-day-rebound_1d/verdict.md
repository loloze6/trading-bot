---
plan: 036-01.g1.e2_deep-month-fall-ten-day-rebound_1d
idea: 036-01.g1.e2_deep-month-fall-ten-day-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1831 of 1831; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 10-day return on forecast (regime bars, 10-bar grid, coins pooled): -0.000434533; OLS slope t: -0.337699 (threshold: confirm: slope t >= 2 with mean excess return of forecast>0 cases > 0; reject: slope t <= -2)
- Supporting check: mean excess 10-day return of grid cases with forecast > 0: 0.013289, passed: True
- Counts: grid cases with a forecast above 0: 174, regime grid cases: 263
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.338 (below 1), 174 cases (30 needed).
- Reading: Regime bars are those with regime_trend 'falling' and regime_agitation 'agitated' on the 0,10,20,... grid of each window. Each coin's mean 10-day return is taken over that same grid across all its windows and all its bars. The slope is a pooled OLS fit of excess return on forecast that includes the zero-forecast regime cases. Fewer than 30 forecast>0 cases gives 'not observable', per the workflow's rule on minimum counts.
- Size: unusual move +1.67 % (t 1.36, the cases of one day together: 148 days) per case over 10 bars, 0.113 of the coin's usual move (16.36 %); normal drift in its direction +0.50 %, total +2.17 %; 208 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.338 (below 1), 174 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/036-01.g1.e2_deep-month-fall-ten-day-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/036-01.g1.e2_deep-month-fall-ten-day-rebound_1d`
Measure: `measure.py`
