---
plan: 103-02_range-over-return-swing-rise_1d
idea: 103-02_range-over-return-swing-rise
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2844 of 2844; 90 % needed).
Evidence:
- Main measure: top minus bottom forecast tercile, drift-adjusted 5-bar forward return: 0.0316906; Welch t: 2.76191 (threshold: Welch t >= 2 confirms (with top mean > 0); Welch t <= -2 rejects)
- Supporting check: top tercile mean drift-adjusted 5-bar return > 0: 0.00985626, passed: True
- Counts: top tercile grid cases: 186, bottom tercile grid cases: 186, regime grid cases with forecast > 0: 559
- Decided by: Welch t of top minus bottom >= 2 and the top tercile's drift-adjusted mean is above 0.
- Reading: Terciles are pooled over all coins and windows by sorting the forecast (ties broken by coin, window and bar order) and taking the lowest and highest thirds of equal size; grid cases need t+5 inside the window; the coin's mean 5-bar return is over all its windows' non-overlapping grid bars.
- Size: unusual move -0.89 % (t -1.09, the cases of one day together: 333 days) per case over 5 bars, -0.070 of the coin's usual move (11.22 %); normal drift in its direction +0.54 %, total -0.36 %; 535 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.04177 on the check half (2022 onward) against +0.03169 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-02_range-over-return-swing-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-02_range-over-return-swing-rise_1d`
Measure: `measure.py`
