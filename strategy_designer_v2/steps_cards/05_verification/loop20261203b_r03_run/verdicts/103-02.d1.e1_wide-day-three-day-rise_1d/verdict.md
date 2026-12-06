---
plan: 103-02.d1.e1_wide-day-three-day-rise_1d
idea: 103-02.d1.e1_wide-day-three-day-rise
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2844 of 2844; 90 % needed).
Evidence:
- Main measure: t of the pooled slope of 3-bar forward excess return (vs coin's mean 3-bar return) on forecast, rising agitated grid bars: 2.80451; OLS slope t: 2.80451 (threshold: confirm if t >= 2 (with down-day slope > 0); reject if t <= -2; at least 100 grid cases in the regime)
- Supporting check: slope on wide down-day grid bars (close below prior close): 0.0015962, passed: True
- Counts: grid cases in the regime: 929, down-day grid cases: 464
- Decided by: The main slope has t >= 2 and the down-day slope estimate is above zero.
- Reading: All rising-agitated grid bars (positions 0,3,6,... of each window) enter the regression including those with forecast 0, the holding mean is the coin's mean of non-overlapping 3-bar returns over all its windows, a down day needs a prior close in the same window, and the plan's 'fewer than 100 grid cases' rule is reported as not observable per the workflow's minimum-count rule.
- Size: unusual move -0.12 % (t -0.22, the cases of one day together: 433 days) per case over 3 bars, -0.006 of the coin's usual move (8.25 %); normal drift in its direction +0.32 %, total +0.20 %; 721 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +3.074 on the check half (2022 onward) against +2.805 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-02.d1.e1_wide-day-three-day-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-02.d1.e1_wide-day-three-day-rise_1d`
Measure: `measure.py`
