---
plan: 041-01.g1_falling-agitated-fall-rebound_1d
idea: 041-01.g1_falling-agitated-fall-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1396 of 1396; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (in-regime, forecast > 0): -5.88781e-05; slope t, day-clustered SE: -0.224592 (threshold: confirm: slope > 0 with t >= 2 and supporting check > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean of position x (next-day return - coin drift), in-regime bars with a position: 0.00107899, passed: True
- Counts: cases with forecast > 0: 1379, distinct days: 627
- Decided by: The slope t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.225 (below 1), 1379 cases (30 needed).
- Reading: The situation is the component's raw value > 0 (a price fall where it is not recorded), long side; cases are in-regime bars (regime_trend 'falling' and regime_agitation 'agitated') with forecast > 0 and a next close in the same window; the slope's t uses OLS with day-clustered standard errors (CR1 small-sample correction); the supporting check uses bars with a nonzero post-rebalance allocation; drift is the mean of all within-window daily returns of the coin; the plan's minimum counts, when not reached, give 'not observable' as the workflow requires.
- Size: unusual move +0.27 % (t 0.97, the cases of one day together: 459 days) per case over 1 bars, 0.049 of the coin's usual move (5.08 %); normal drift in its direction +0.08 %, total +0.35 %; 933 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.225 (below 1), 1379 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/041-01.g1_falling-agitated-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/041-01.g1_falling-agitated-fall-rebound_1d`
Measure: `measure.py`
