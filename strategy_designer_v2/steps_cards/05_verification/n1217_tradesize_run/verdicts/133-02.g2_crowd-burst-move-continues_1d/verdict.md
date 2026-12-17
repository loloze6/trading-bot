---
plan: 133-02.g2_crowd-burst-move-continues_1d
idea: 133-02.g2_crowd-burst-move-continues
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean signed 10-bar excess return over holding: 0.0295825; t of the mean, cases of one day summed: 2.07861 (threshold: confirm: mean > 0 with t >= 2 and upper |forecast| half beats lower; reject: mean < 0 with t <= -2)
- Supporting check: upper minus lower |forecast| half mean signed excess return: 0.0480103, passed: True
- Counts: cases: 537, independent case-days: 209
- Decided by: The mean signed excess return is above 0 with t >= 2 and the upper |forecast| half beats the lower half.
- Reading: Raw count and size values are read from whichever slot's recorded component is present, the 3-day move is close[t]/close[t-3]-1 inside the window (the first 3 bars of a window, where it cannot be computed, are left out of the agreement), a case's day is its UTC calendar date, the |forecast| split puts cases strictly above the median in the upper half and the rest in the lower half, and fewer than 30 independent case-days gives 'not observable'.
- Size: unusual move +2.15 % (t 3.04, the cases of one day together: 935 days) per case over 10 bars, 0.095 of the coin's usual move (16.98 %); normal drift in its direction +0.16 %, total +2.31 %; 1550 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.008261 on the check half (2022 onward) against +0.02958 on every window
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-02.g2_crowd-burst-move-continues_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-02.g2_crowd-burst-move-continues_1d`
Measure: `measure.py`
