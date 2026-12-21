---
plan: 103-02_range-over-return-swing-rise_1d
idea: 103-02_range-over-return-swing-rise
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (7198 of 7198; 90 % needed).
Evidence:
- Main measure: top minus bottom forecast tercile, drift-adjusted 5-bar forward return: 0.0108537; Welch t: 1.23849 (threshold: Welch t >= 2 confirms (with top mean > 0); Welch t <= -2 rejects)
- Supporting check: top tercile mean drift-adjusted 5-bar return > 0: 0.0102141, passed: True
- Counts: top tercile grid cases: 468, bottom tercile grid cases: 468, regime grid cases with forecast > 0: 1406
- Decided by: Welch t of top minus bottom lies between -2 and 2.
- Reading: Terciles are pooled over all coins and windows by sorting the forecast (ties broken by coin, window and bar order) and taking the lowest and highest thirds of equal size; grid cases need t+5 inside the window; the coin's mean 5-bar return is over all its windows' non-overlapping grid bars.
- Size: unusual move -0.11 % (t -0.18, the cases of one day together: 707 days) per case over 5 bars, -0.009 of the coin's usual move (11.90 %); normal drift in its direction +0.67 %, total +0.56 %; 1359 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.238 (not below 1), 468 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-02_range-over-return-swing-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/common/backtests/103-02_range-over-return-swing-rise_1d`
Measure: `measure.py`
