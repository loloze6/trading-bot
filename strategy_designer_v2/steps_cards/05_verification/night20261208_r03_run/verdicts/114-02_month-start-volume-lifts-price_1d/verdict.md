---
plan: 114-02_month-start-volume-lifts-price_1d
idea: 114-02_month-start-volume-lifts-price
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of the excess 2-bar forward return on the forecast, first-of-month bars: 0.000707324; slope t, cases summed per date: 1.26851 (threshold: confirm: slope t >= +2 and top-minus-bottom third > 0; reject: slope t <= -2)
- Supporting check: mean excess 2-bar return, top third minus bottom third of forecasts: 0.0168333, passed: True
- Counts: first-of-month cases: 924, distinct dates: 124
- Decided by: The slope's t lies between -2 and +2.
- Reading: All first-of-month bars with a full 2-bar forward return inside their window are cases (including bars whose forecast is 0; they are a month apart so none overlap); the coin's mean 2-bar return comes from the non-overlapping grid of all its windows; the slope's t is date-clustered (each case's score x-deviation times residual summed per date, with a G/(G-1) correction); thirds are the lowest and highest floor(n/3) cases ranked by forecast.
- Size: unusual move +1.07 % (t 1.64, the cases of one day together: 117 days) per case over 2 bars, 0.154 of the coin's usual move (7.46 %); normal drift in its direction +0.25 %, total +1.32 %; 654 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.269 (not below 1), 924 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-02_month-start-volume-lifts-price_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02_month-start-volume-lifts-price_1d`
Measure: `measure.py`
