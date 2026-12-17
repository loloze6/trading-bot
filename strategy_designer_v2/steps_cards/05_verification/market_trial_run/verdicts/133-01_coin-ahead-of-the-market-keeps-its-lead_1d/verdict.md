---
plan: 133-01_coin-ahead-of-the-market-keeps-its-lead_1d
idea: 133-01_coin-ahead-of-the-market-keeps-its-lead
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of the next demeaned 5-day relative move on the forecast (5-bar grid, pooled): 0.000153336; slope t, standard errors clustered by day: 1.19773 (threshold: confirm if slope t >= 2 and supporting mean > 0; reject if slope t <= -2; else inconclusive; at least 300 distinct days with cases)
- Supporting check: mean of sign(forecast) x next demeaned relative move: 0.00106571, passed: True
- Counts: distinct days with cases: 617, cases: 3419
- Decided by: The slope's t is 1.20, between -2 and 2.
- Reading: Cases are grid bars (positions 0,5,10,... of each window) with a forecast and a recorded rel5 value 5 bars later in the same window; the next relative move is rel5's last_history_value at t+5 minus that coin's mean of these grid outcomes over all its windows; the slope is of that move on the forecast (the predictive direction), its t uses standard errors clustered by UTC day; the supporting mean is over all the same cases; the plan's 300-day minimum, if unmet, gives 'not observable'.
- Size: unusual move +0.42 % (t 1.95, the cases of one day together: 1574 days) per case over 5 bars, 0.033 of the coin's usual move (10.60 %); normal drift in its direction -0.01 %, total +0.41 %; 2624 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.198 (not below 1), 617 cases (30 needed)
Plan: `steps_cards/03_test_plan/market_trial_run/plans/133-01_coin-ahead-of-the-market-keeps-its-lead_1d.md`
Record: `steps_cards/04_backtest/market_trial_run/backtests/133-01_coin-ahead-of-the-market-keeps-its-lead_1d`
Measure: `measure.py`
