---
plan: 133-01.c1.c1.g1_rising-market-broad-move-carries_1d
idea: 133-01.c1.c1.g1_rising-market-broad-move-carries
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (10308 of 10308; 90 % needed).
Evidence:
- Main measure: t of the mean of per-day sums of (forecast/10) x (3-bar forward return minus coin's mean 3-bar return): 0.0228358; t of the mean of day sums: 1.63894 (threshold: confirm: t >= 2 over at least 30 independent days with the supporting check passed; reject: t <= -2 over at least 30 days)
- Supporting check: largest third by |forecast| minus smallest third, mean forecast-signed excess 3-bar return: 0.00356229, passed: True
- Counts: independent days: 983, cases: 3365
- Decided by: The t is between -2 and 2, which the plan calls inconclusive.
- Reading: Situation check: an active bar agrees when the recorded raw market_move (recomputed from the closes where not recorded) is nonzero with the forecast's sign; cases are bars at grid positions 0,3,6,... of each window with regime_trend 'rising', nonzero forecast and a forward 3-bar return inside the window; the coin's mean 3-bar return is over its non-overlapping grid returns in all windows; grid days are UTC dates of the case bars; thirds are floor(n/3) cases at each end of the |forecast| ordering (ties broken by time then coin); fewer than 30 days with cases is 'not observable'.
- Size: unusual move +0.10 % (t 0.29, the cases of one day together: 929 days) per case over 3 bars, 0.016 of the coin's usual move (9.04 %); normal drift in its direction +0.03 %, total +0.13 %; 3080 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.639 (not below 1), 3365 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_mkttrend_run/plans/133-01.c1.c1.g1_rising-market-broad-move-carries_1d.md`
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c1.c1.g1_rising-market-broad-move-carries_1d`
Measure: `measure.py`
