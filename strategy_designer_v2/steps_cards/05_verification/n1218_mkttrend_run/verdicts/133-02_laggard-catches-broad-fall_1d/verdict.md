---
plan: 133-02_laggard-catches-broad-fall_1d
idea: 133-02_laggard-catches-broad-fall
fit: exact
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-bar move per short case, sign flipped (short direction): 0.00615651; t of the mean, cases summed per day: 1.97452 (threshold: confirm: mean > 0 with t >= 2 (and supporting check passes); reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move, top half of |forecast| minus bottom half > 0: -0.00649805, passed: False
- Counts: distinct days with cases: 1092, cases: 2900
- Decided by: The t of the mean unusual move lies between -2 and 2.
- Reading: A case is the first short bet (forecast more negative by >= 2 points than its least-negative level since the last bet, reset at flat or a side change) in each 5-bar grid cell of its window, the drift is the coin's mean 5-bar grid return over all its windows, the halves are the floor(n/2) cases with the smallest and largest |forecast| (middle case dropped when n is odd), and fewer than 30 case days is reported as not observable per the minimum-count rule.
- Size: unusual move +0.62 % (t 1.98, the cases of one day together: 1092 days) per case over 5 bars, 0.049 of the coin's usual move (12.08 %); normal drift in its direction -0.78 %, total -0.17 %; 2900 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.975 (not below 1), 1092 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_mkttrend_run/plans/133-02_laggard-catches-broad-fall_1d.md`
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-02_laggard-catches-broad-fall_1d`
Measure: `measure.py`
