---
plan: 135-01_rising-market-shock-next-rise_1d
idea: 135-01_rising-market-shock-next-rise
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (10039 of 10039; 90 % needed).
Evidence:
- Main measure: OLS slope of next-day excess return on forecast, rising-regime bars: 0.000534451; t of the slope: 2.55198 (threshold: confirm: slope > 0 with t >= 2 (and supporting check passes); reject: slope < 0 with t <= -2)
- Supporting check: top-fifth mean next-day excess return > 0 on up-shock and on down-shock days: 0.00321696, passed: True
- Counts: rising-regime bars with a forecast: 9955, top-fifth up-shock bars: 1731, top-fifth down-shock bars: 2175
- Decided by: The slope is positive with t >= 2 and the top-fifth excess return is above 0 for both shock signs.
- Reading: Rising-regime bars are those with regime_trend == 'rising' and a non-missing forecast (zero forecasts included) and a next-day return inside the window; the excess return subtracts the coin's mean one-day return over all its windows; the slope is ordinary least squares with an intercept, pooled over coins and windows, t = slope / its standard error; the top fifth is the pooled rising-regime bars with forecast at or above the 80th percentile; up/down-shock days are read from the non-zero shock_up/shock_down raw value (the bar's own return where not recorded).
- Size: unusual move +0.14 % (t 0.70, the cases of one day together: 1695 days) per case over 1 bars, 0.015 of the coin's usual move (5.34 %); normal drift in its direction +0.17 %, total +0.31 %; 3260 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0001811 on the check half (2022 onward) against +0.0005345 on every window
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/135-01_rising-market-shock-next-rise_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/135-01_rising-market-shock-next-rise_1d`
Measure: `measure.py`
