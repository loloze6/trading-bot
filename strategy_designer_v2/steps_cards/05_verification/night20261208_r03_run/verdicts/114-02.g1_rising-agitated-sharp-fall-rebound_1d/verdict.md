---
plan: 114-02.g1_rising-agitated-sharp-fall-rebound_1d
idea: 114-02.g1_rising-agitated-sharp-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1948 of 1948; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return (in-regime, forecast > 0): 0.00303832; t of the weighted mean, cases summed per day: 1.06914 (threshold: confirm: > 0 with t >= 2 and slope > 0; reject: < 0 with t <= -2; else inconclusive)
- Supporting check: OLS slope of next-day excess return on forecast: 0.000522907, passed: True
- Counts: in-regime fall days (cases): 1929, distinct days: 911
- Decided by: t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Cases are in-regime bars (regime_trend rising, regime_agitation agitated) with forecast > 0 and a next-day return inside the window, the coin's mean is the mean of all its next-day returns across all windows, and the weighted mean's t uses a day-clustered standard error (forecast-weighted deviations summed per day, K/(K-1) correction).
- Size: unusual move +0.24 % (t 0.86, the cases of one day together: 667 days) per case over 1 bars, 0.047 of the coin's usual move (5.19 %); normal drift in its direction +0.11 %, total +0.34 %; 1310 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.069 (not below 1), 1929 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-02.g1_rising-agitated-sharp-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.g1_rising-agitated-sharp-fall-rebound_1d`
Measure: `measure.py`
