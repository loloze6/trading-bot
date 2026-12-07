---
plan: 104-02.d1.b1_stretch-near-low-more-coins_1d
idea: 104-02.d1.b1_stretch-near-low-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1926 of 1926; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-day return on forecast (forecast>0 bars, non-overlapping 5-bar grid): 0.00328406; OLS slope t: 2.07926 (threshold: confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2; else inconclusive; at least 100 cases)
- Supporting check: mean excess 5-day return of the cases (before costs) > 0: -0.0133883, passed: False
- Counts: independent 5-bar cases: 336
- Decided by: The slope's t is 2 or more but the mean excess return is at or below 0 (inconclusive rule).
- Reading: The location is rebuilt from prices as close < (3-bar max high + 3-bar min low)/2 with the current bar included, inside each window, and the first two bars of a window (range not computable) are left out of the agreement share; cases are the forecast>0 bars at positions 0,5,10,... of each window with a 5-bar return inside the window, the coin's mean 5-day return is taken on the same grid over all its windows, and the plan's 'at least 100 cases' minimum is applied as 'not observable' when unmet.
- Size: unusual move -1.14 % (t -1.56, the cases of one day together: 418 days) per case over 5 bars, -0.093 of the coin's usual move (11.90 %); normal drift in its direction +0.65 %, total -0.48 %; 677 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.079 (not below 1), 336 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/104-02.d1.b1_stretch-near-low-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/104-02.d1.b1_stretch-near-low-more-coins_1d`
Measure: `measure.py`
