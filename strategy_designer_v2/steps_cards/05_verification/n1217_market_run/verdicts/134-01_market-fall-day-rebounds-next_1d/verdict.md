---
plan: 134-01_market-fall-day-rebounds-next_1d
idea: 134-01_market-fall-day-rebounds-next
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean excess next-day return (forecast > 0): 0.00267907; day-clustered t: 1.50935 (threshold: confirm: > 0 with day-clustered t >= 2 and supporting check passing; reject: < 0 with day-clustered t <= -2)
- Supporting check: top third minus bottom third mean excess return, by forecast: 0.00383294, passed: True
- Counts: distinct market-fall days with forecast > 0: 1807, cases (coin-bars with forecast > 0): 13793
- Decided by: The day-clustered t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Every bar with forecast > 0 and a next close in the same window is a case (horizon 1, so the grid is every bar); the coin's mean daily return is over all its windows; the day-clustered t uses weighted-mean residuals summed per UTC day with a G/(G-1) correction; the thirds are floor(n/3) cases from each end of all pooled cases sorted by forecast; the 100-day minimum counts distinct UTC days among the cases and, being a minimum count, gives 'not observable'; the situation is the raw market move (last_history_value, or market_return where missing) below 0 with forecast > 0.
- Size: unusual move +0.08 % (t 0.49, the cases of one day together: 1205 days) per case over 1 bars, 0.011 of the coin's usual move (5.50 %); normal drift in its direction +0.13 %, total +0.21 %; 9185 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.509 (not below 1), 13793 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/134-01_market-fall-day-rebounds-next_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/134-01_market-fall-day-rebounds-next_1d`
Measure: `measure.py`
