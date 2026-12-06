---
plan: 104-02.d1_stretch-with-close-near-low_1d
idea: 104-02.d1_stretch-with-close-near-low
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1341 of 1341; 90 % needed).
Evidence:
- Main measure: OLS slope t of 5-bar excess forward return on forecast (forecast > 0, non-overlapping grid, coins pooled): 1.98729; OLS slope t: 1.98729 (threshold: confirm: slope t >= 2 and mean excess > 0 with >= 50 grid cases; reject: slope t <= -2 with >= 50 grid cases)
- Supporting check: mean excess 5-bar return over the same cases above 0: -0.0105947, passed: False
- Counts: grid cases with a forecast above 0: 219
- Decided by: Slope t lies between -2 and 2.
- Reading: The situation is recomputed from prices as close < (max high + min low)/2 over the current and two previous bars of the same window (the detector's loc3 is not recorded), bars where it cannot be computed are left out of the agreement, and the coin's mean 5-bar return is taken on the same non-overlapping grid over all its windows.
- Size: unusual move -1.57 % (t -1.99, the cases of one day together: 300 days) per case over 5 bars, -0.146 of the coin's usual move (11.22 %); normal drift in its direction +0.54 %, total -1.03 %; 474 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.987 (not below 1), 219 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/104-02.d1_stretch-with-close-near-low_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/104-02.d1_stretch-with-close-near-low_1d`
Measure: `measure.py`
