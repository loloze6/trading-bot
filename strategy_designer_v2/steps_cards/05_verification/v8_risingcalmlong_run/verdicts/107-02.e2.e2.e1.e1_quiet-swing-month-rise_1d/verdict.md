---
plan: 107-02.e2.e2.e1.e1_quiet-swing-month-rise_1d
idea: 107-02.e2.e2.e1.e1_quiet-swing-month-rise
fit: adapted
status: mismatch
---
Situation check: 75 % of the active bars are bars of the plan's situation on its side (90 % needed).
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2732 of 2732; 90 % needed).
- Decided by: Fewer than 90 % of the bars with a non-zero forecast are long bars where the 20-day swing is below its past-year mean: the forecast does not follow the plan's low-swing situation.
- Reading: Situation taken as the raw swing ratio (20-day swing / its 365-day mean) below 1 with a positive forecast; coin mean 20-bar return taken over all grid bars of all its windows; slope t uses OLS with standard errors clustered by calendar date (UTC), with the usual small-sample correction.
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/107-02.e2.e2.e1.e1_quiet-swing-month-rise_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-02.e2.e2.e1.e1_quiet-swing-month-rise_1d`
Measure: `measure.py`
