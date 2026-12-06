---
plan: 097-02.b1_peak-drop-extends-more-coins_1d
idea: 097-02.b1_peak-drop-extends-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2746 of 2746; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of excess 10-bar return on raw drop (regime grid cases): -0.028328; OLS slope t: -1.84615 (threshold: confirm if slope t <= -2 (with supporting check); reject if slope t >= +2; else inconclusive)
- Supporting check: mean excess 10-bar return of top third by drop (< 0): -0.022639, passed: True
- Counts: grid cases in the regime with a drop above 0: 247, grid cases in the regime (regression): 371, top-third cases: 123
- Decided by: The slope's t is between -2 and +2 (inconclusive rule).
- Reading: Situation bars are bars whose close is below the highest close of the last 5 bars of the window (or with a nonzero recorded raw drop), on the short side; grid cases are positions 0,10,20,... of each window in the rising agitated regime with a recorded raw drop and a 10-bar forward return inside the window (rows without the recorded drop are left out), the coin's mean is over all its grid returns in all windows, the regression uses all such cases with an intercept, the top third is the floor(n/3) cases with the largest drop, and the minimum count of 30 cases with drop above 0 gives 'not observable' when not reached.
- Size: unusual move +1.59 % (t 1.33, the cases of one day together: 253 days) per case over 10 bars, 0.101 of the coin's usual move (15.04 %); normal drift in its direction -1.47 %, total +0.12 %; 387 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.846 (not below 1), 123 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/097-02.b1_peak-drop-extends-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/097-02.b1_peak-drop-extends-more-coins_1d`
Measure: `measure.py`
