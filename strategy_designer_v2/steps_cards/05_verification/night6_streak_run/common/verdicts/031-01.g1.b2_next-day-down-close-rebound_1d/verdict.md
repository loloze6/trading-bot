---
plan: 031-01.g1.b2_next-day-down-close-rebound_1d
idea: 031-01.g1.b2_next-day-down-close-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of (forecast/10) x (next-day return minus coin mean daily return): 0.00107339; t of the mean, cases summed per day: 1.7882 (threshold: t >= 2.0 (with top third above bottom third) confirms; t <= -2.0 rejects)
- Supporting check: top-third minus bottom-third mean excess next-day return (forecast > 0): 0.00473789, passed: True
- Counts: distinct days with forecast > 0: 3270, cases in main measure: 53971, days in main measure: 3864, bars with forecast > 0 and next-day return: 27099
- Decided by: The main measure's t = 1.79 lies between -2.0 and 2.0.
- Reading: Situation = recorded raw scaled return < 0 (down day) with long side (forecast > 0); main t = mean over its standard error with case deviations summed per calendar day (K/(K-1) correction), all bars with a next-day return counted (zero forecasts add 0); thirds of forecast > 0 bars by forecast rank (ties broken by order), top = rank > 2n/3, bottom = rank <= n/3; minimum = distinct UTC days with any forecast > 0, and below it the status is 'not observable'.
- Size: unusual move +0.07 % (t 0.55, the cases of one day together: 2649 days) per case over 1 bars, 0.012 of the coin's usual move (5.36 %); normal drift in its direction +0.13 %, total +0.19 %; 17499 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.788 (not below 1), 53971 cases (30 needed)
Plan: `steps_cards/03_test_plan/night6_streak_run/plans/031-01.g1.b2_next-day-down-close-rebound_1d.md`
Record: `steps_cards/04_backtest/night6_streak_run/common/backtests/031-01.g1.b2_next-day-down-close-rebound_1d`
Measure: `measure.py`
