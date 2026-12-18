---
plan: 133-01.c2_laggard-rises-in-agitated-uptrend_1d
idea: 133-01.c2_laggard-rises-in-agitated-uptrend
fit: exact
status: mismatch
---
Situation check: 87 % of the active bars are bars of the plan's situation on its side (90 % needed).
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1103 of 1103; 90 % needed).
- Decided by: Fewer than 90% of the bars with a non-zero forecast are long bars where the 3-day breadth > 0, the market's 3-day move > 0 and the coin's 3-day move minus the market's < 0, as the Fidelity's situation requires.
- Reading: Breadth and the coin-vs-market lag recomputed from the coin's and the other coins' 3-day close returns within each window; the market move read from the recorded market_rise raw value where present, else the mean 3-day return of the coin and the other coins.
Plan: `steps_cards/03_test_plan/n1218_mkttrend_run/plans/133-01.c2_laggard-rises-in-agitated-uptrend_1d.md`
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c2_laggard-rises-in-agitated-uptrend_1d`
Measure: `measure.py`
