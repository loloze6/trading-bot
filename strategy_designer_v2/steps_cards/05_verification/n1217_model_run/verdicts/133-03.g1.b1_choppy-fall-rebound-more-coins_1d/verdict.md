---
plan: 133-03.g1.b1_choppy-fall-rebound-more-coins_1d
idea: 133-03.g1.b1_choppy-fall-rebound-more-coins
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (3408 of 3408; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (choppy, forecast > 0): 0.000357165; slope t, day-clustered (each day's cases summed into one): 2.15201 (threshold: confirm: t >= 2 with mean excess return > 0; reject: t <= -2; otherwise inconclusive)
- Supporting check: mean next-day excess return on choppy bars with forecast > 0: 0.0021534, passed: True
- Counts: down-day bars in the choppy regime: 3377, distinct days: 1681
- Decided by: The slope's t is 2 or more and the mean excess return on down-day bars is above 0.
- Reading: Horizon 1 bar so every bar is its own case; the down-day bars in the choppy regime are the bars with regime_trend 'choppy', forecast above 0 and a next close in the same window (the fitted sample); the excess return removes the coin's mean 1-day return over all its windows; the slope's t uses a day-clustered sandwich error (sums of x-deviation times residual per UTC day, with a G/(G-1) correction); the plan's minimum counts, listed under inconclusive, are applied as 'not observable' per the workflow.
- Size: unusual move +0.08 % (t 0.43, the cases of one day together: 1241 days) per case over 1 bars, 0.022 of the coin's usual move (5.34 %); normal drift in its direction +0.16 %, total +0.24 %; 2298 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0002079 on the check half (2022 onward) against +0.0003572 on every window
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/133-03.g1.b1_choppy-fall-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-03.g1.b1_choppy-fall-rebound-more-coins_1d`
Measure: `measure.py`
