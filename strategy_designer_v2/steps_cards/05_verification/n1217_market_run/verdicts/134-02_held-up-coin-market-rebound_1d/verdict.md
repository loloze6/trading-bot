---
plan: 134-02_held-up-coin-market-rebound_1d
idea: 134-02_held-up-coin-market-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean next-day excess return (close[t+1]/close[t]-1 minus coin's mean daily return) on forecast>0 bars: -7.23966e-05; t of the mean of day-summed excess returns: -0.0605015 (threshold: confirm: mean > 0 with t >= 2 (day-summed cases) and slope on forecast > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of next-day excess return on forecast: 0.000186669, passed: True
- Counts: distinct days with a case: 1639, cases (coin-bars with forecast > 0): 6434
- Decided by: The t lies between -2 and 2, meeting neither the confirm nor the reject rule. No effect (common/verdicts.md): t in the idea's direction -0.061 (below 1), 1639 cases (30 needed).
- Reading: The value is the mean excess return per case while t uses cases summed per UTC day, holding is each coin's mean 1-bar return over all its windows, the slope is a per-case OLS, and fewer than 100 distinct days is reported as not observable.
- Size: unusual move -0.03 % (t -0.25, the cases of one day together: 1350 days) per case over 1 bars, -0.005 of the coin's usual move (5.50 %); normal drift in its direction +0.14 %, total +0.11 %; 4863 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.061 (below 1), 1639 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/134-02_held-up-coin-market-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/134-02_held-up-coin-market-rebound_1d`
Measure: `measure.py`
