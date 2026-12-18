---
plan: 133-08_monthly-laggard-bought-back_1d
idea: 133-08_monthly-laggard-bought-back
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of (forecast/10) x (7-day return minus the coin's mean 7-day return) on the 7-bar grid: 0.00105709; day-grouped t: 0.297658 (threshold: confirm: above 0 with day-grouped t >= 2 and the check passing; reject: below 0 with day-grouped t <= -2)
- Supporting check: top-third minus bottom-third mean 7-day excess return (forecast > 0): 0.0244523, passed: True
- Counts: grid cases with forecast > 0: 2273, distinct days of those cases: 475
- Decided by: the day-grouped t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.298 (below 1), 475 cases (30 needed).
- Reading: The mean is taken over all grid bars (forecast 0 contributing 0), the coin's mean 7-day return is the mean of its grid returns over all windows, the day-grouped t sums deviations per UTC day, and the thirds are the lowest and highest n//3 grid cases with forecast > 0 ranked by forecast.
- Size: unusual move +0.35 % (t 0.77, the cases of one day together: 1405 days) per case over 7 bars, 0.024 of the coin's usual move (14.54 %); normal drift in its direction +0.90 %, total +1.25 %; 2111 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.298 (below 1), 475 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-08_monthly-laggard-bought-back_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-08_monthly-laggard-bought-back_1d`
Measure: `measure.py`
