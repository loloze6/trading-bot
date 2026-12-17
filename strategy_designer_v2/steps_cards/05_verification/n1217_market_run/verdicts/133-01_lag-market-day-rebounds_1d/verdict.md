---
plan: 133-01_lag-market-day-rebounds_1d
idea: 133-01_lag-market-day-rebounds
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of excess 3-day return on forecast, over forecast>0 grid cases: 0.000211179; slope t (day-clustered): 0.768982 (threshold: confirm: slope t >= 2 with mean excess > 0; reject: slope t <= -2)
- Supporting check: mean excess 3-day return over cases > 0: 3.34947e-05, passed: True
- Counts: grid cases with forecast > 0: 5432, distinct days: 1182
- Decided by: Inconclusive: the slope's t is between -2 and 2 (or undefined). No effect (common/verdicts.md): t in the idea's direction +0.769 (below 1), 5432 cases (30 needed).
- Reading: Cases are forecast>0 bars at positions 0,3,6,... of each window with a 3-bar return inside the window; the coin's mean 3-day return is taken on the same non-overlapping grid over all its windows; 'cases of one day summed together' is read as a day-clustered standard error of the OLS slope (residual x centred-forecast scores summed per UTC day, CR1 correction).
- Size: unusual move +0.00 % (t 0.02, the cases of one day together: 2977 days) per case over 3 bars, 0.002 of the coin's usual move (9.00 %); normal drift in its direction +0.40 %, total +0.40 %; 7697 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.769 (below 1), 5432 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/133-01_lag-market-day-rebounds_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-01_lag-market-day-rebounds_1d`
Measure: `measure.py`
