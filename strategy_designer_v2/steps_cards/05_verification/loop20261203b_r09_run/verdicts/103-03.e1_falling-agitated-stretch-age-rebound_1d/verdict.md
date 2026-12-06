---
plan: 103-03.e1_falling-agitated-stretch-age-rebound_1d
idea: 103-03.e1_falling-agitated-stretch-age-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1592 of 1592; 90 % needed).
Evidence:
- Main measure: slope of 10-bar excess return on the forecast, regime grid cases pooled: 0.00117721; OLS slope t: 0.447467 (threshold: slope t >= 2 (with top third above bottom third) confirms; slope t <= -2 rejects)
- Supporting check: top-third minus bottom-third mean excess 10-bar return (Welch t > 0): 1.11939, passed: True
- Counts: regime grid cases: 147, cases in the top third: 49, cases in the bottom third: 49
- Decided by: The slope's t is 0.45, between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.447 (below 1), 49 cases (30 needed).
- Reading: A regime bar is a grid bar with regime_trend 'falling' and regime_agitation 'agitated' whose 10-bar forward close lies in the same window. Holding is each coin's mean 10-bar return over all its grid cells in all windows. The thirds are the floor(n/3) lowest and highest cases after a stable sort by forecast, so tied forecasts are split by time order.
- Size: unusual move +0.29 % (t 0.16, the cases of one day together: 52 days) per case over 10 bars, 0.049 of the coin's usual move (11.53 %); normal drift in its direction +0.02 %, total +0.31 %; 66 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.447 (below 1), 49 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r09_run/plans/103-03.e1_falling-agitated-stretch-age-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/103-03.e1_falling-agitated-stretch-age-rebound_1d`
Measure: `measure.py`
