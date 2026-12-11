---
plan: 122-02.d2_burst-ending-a-long-leg_1d
idea: 122-02.d2_burst-ending-a-long-leg
fit: adapted
status: mismatch
---
Situation check: 49 % of the active bars are bars of the plan's situation on its side (90 % needed).
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2716 of 2716; 90 % needed).
- Decided by: Only 48.6% of the bars with a nonzero forecast are long bars of a 60-day leg down with part of the fall in the last 3 days and an age beyond 3 days (below 90 %).
- Reading: The situation is a bar whose raw burst share is above 0 and whose raw leg age is above 0 (a fall from the 60-day closing high, partly in the last 3 days, after the leg ran beyond 3 days), on the long side; cases are falling-agitated grid bars including forecast 0, the slope is OLS of excess return on forecast with a day-clustered standard error (G/(G-1) correction), the top third is the nonzero-forecast cases at or above the 2/3 quantile of nonzero forecasts, and distinct days are counted on the nonzero-forecast cases.
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/122-02.d2_burst-ending-a-long-leg_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/122-02.d2_burst-ending-a-long-leg_1d`
Measure: `measure.py`
