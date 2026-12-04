---
plan: 107-02.b1_steady-rise-more-coins_1d
idea: 107-02.b1_steady-rise-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (436 of 436; 90 % needed).
Evidence:
- Main measure: slope of coin-demeaned 10-bar forward return on forecast (rising calm, 10-bar grid): 0.00348394; t of slope, day-clustered: 1.8037 (threshold: confirm: slope > 0 with t >= 2 (day-clustered); reject: slope < 0 with t <= -2)
- Supporting check: forecast slope with past 20-day return as control: 0.00191637, passed: True
- Counts: grid cases: 248, distinct days: 115
- Decided by: The main t is between -2 and 2.
- Reading: Grid cases are all rising-calm grid bars with a non-missing forecast (zeros included); the coin's mean 10-bar return is taken over all grid bars of all its windows; the t sums each day's regression contributions into one cluster (cluster-robust OLS, G/(G-1) correction); the control is close[t]/close[t-20]-1 inside the window, rows without it dropped from the controlled regression; the situation is the recorded raw steadiness value > 0 with a positive forecast (long side).
- Size: unusual move +0.10 % (t 0.05, the cases of one day together: 73 days) per case over 10 bars, 0.008 of the coin's usual move (15.20 %); normal drift in its direction +1.42 %, total +1.52 %; 75 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.804 (not below 1), 248 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r08_run/plans/107-02.b1_steady-rise-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r08_run/backtests/107-02.b1_steady-rise-more-coins_1d`
Measure: `measure.py`
