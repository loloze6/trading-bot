---
plan: 133-01.c1.d1.b2_lag-on-market-down-days_1d
idea: 133-01.c1.d1.b2_lag-on-market-down-days
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (1897 of 1897; 90 % needed).
Evidence:
- Main measure: mean excess next-bar return on forecast > 0 bars (vs coin's mean daily return): 0.0047651; t of the mean, same-day cases summed: 1.39105 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean excess above median forecast minus at/below median (> 0): 0.00390084, passed: True
- Counts: cases: 1864, distinct days: 820
- Decided by: The t of the mean excess lies between -2 and 2.
- Reading: Cases are every bar with forecast > 0 whose next bar is in the same window, the coin's mean daily return is the mean of all its one-bar returns across its windows, the t uses a standard error with deviations summed per UTC day, and the median split puts cases equal to the median in the lower group.
- Size: unusual move +0.31 % (t 1.10, the cases of one day together: 677 days) per case over 1 bars, 0.057 of the coin's usual move (5.40 %); normal drift in its direction +0.13 %, total +0.44 %; 1352 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.391 (not below 1), 1864 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/133-01.c1.d1.b2_lag-on-market-down-days_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-01.c1.d1.b2_lag-on-market-down-days_1d`
Measure: `measure.py`
