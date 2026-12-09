---
plan: 114-02.g1.b1.b2_sharp-fall-rebound-rising-market_1d
idea: 114-02.g1.b1.b2_sharp-fall-rebound-rising-market
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (4523 of 4523; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return, rising regime, forecast > 0: 0.00407537; t of the weighted mean, cases summed per day: 1.74951 (threshold: confirm: positive with day-clustered t >= 2 and supporting check passes; reject: negative with t <= -2)
- Supporting check: top third minus bottom third by forecast, mean next-day excess return (Welch t): 2.28253, passed: True
- Counts: bars with forecast > 0: 4476, distinct days: 1719
- Decided by: The main measure's t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive.
- Reading: Cases and the minimum counts are the bars with regime_trend 'rising', forecast > 0 and a next close in the same window, the excess uses each coin's mean next-day return over all its windows, the t sums the weighted deviations per UTC day, and the thirds are n//3 bars from each end ranked by forecast with ties broken by time then coin.
- Size: unusual move +0.32 % (t 1.36, the cases of one day together: 1321 days) per case over 1 bars, 0.049 of the coin's usual move (5.39 %); normal drift in its direction +0.16 %, total +0.47 %; 3086 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.750 (not below 1), 1719 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-02.g1.b1.b2_sharp-fall-rebound-rising-market_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.g1.b1.b2_sharp-fall-rebound-rising-market_1d`
Measure: `measure.py`
