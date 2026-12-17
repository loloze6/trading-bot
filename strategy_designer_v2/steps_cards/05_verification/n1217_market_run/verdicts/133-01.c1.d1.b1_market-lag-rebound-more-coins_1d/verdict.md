---
plan: 133-01.c1.d1.b1_market-lag-rebound-more-coins_1d
idea: 133-01.c1.d1.b1_market-lag-rebound-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (4541 of 4541; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return (forecast > 0): 0.00257829; t of the weighted mean, cases of one day together (n = days): 1.51376 (threshold: confirm t >= +2 with supporting difference > 0; reject t <= -2)
- Supporting check: mean excess above minus below median positive forecast: 0.002826, passed: True
- Counts: cases: 4494, distinct days: 1962
- Decided by: Inconclusive: t lies between -2 and +2.
- Reading: Cases are all bars with forecast > 0 (horizon 1 bar, so every bar is on the grid), regime not re-filtered; the coin's mean daily return is over all its windows' next-day returns; the day-clustered t uses per-day sums of forecast x (excess - weighted mean) with n = days; the supporting check compares unweighted mean excess above vs below the median positive forecast (cases equal to the median left out); the plan's 'below 300 cases / 100 days' rule is reported as 'not observable'.
- Size: unusual move +0.09 % (t 0.58, the cases of one day together: 1500 days) per case over 1 bars, 0.023 of the coin's usual move (5.40 %); normal drift in its direction +0.14 %, total +0.24 %; 2656 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.514 (not below 1), 4494 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/133-01.c1.d1.b1_market-lag-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-01.c1.d1.b1_market-lag-rebound-more-coins_1d`
Measure: `measure.py`
