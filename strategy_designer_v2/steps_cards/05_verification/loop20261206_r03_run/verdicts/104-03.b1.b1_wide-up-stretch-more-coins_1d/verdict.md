---
plan: 104-03.b1.b1_wide-up-stretch-more-coins_1d
idea: 104-03.b1.b1_wide-up-stretch-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2143 of 2143; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar excess return (vs coin holding) on forecast: 0.00244971; OLS t of slope: 1.72503 (threshold: confirm: slope > 0 with t >= 2 and forecast-weighted mean excess > 0; reject: slope < 0 with t <= -2; otherwise inconclusive; at least 100 grid cases)
- Supporting check: forecast-weighted mean 5-bar excess return > 0: 0.0128877, passed: True
- Counts: grid cases with forecast > 0: 444
- Decided by: The slope's |t| is below 2.
- Reading: Grid at positions 0,5,10,... of each window with the 5-bar return inside the window; the coin's holding mean is the mean of its grid 5-bar returns over all its windows; all grid bars with forecast > 0 are used, without a further regime filter; first 3 rows of a window are left out of the agreement share.
- Size: unusual move +0.98 % (t 1.38, the cases of one day together: 404 days) per case over 5 bars, 0.095 of the coin's usual move (11.90 %); normal drift in its direction +0.70 %, total +1.68 %; 611 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.725 (not below 1), 444 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/104-03.b1.b1_wide-up-stretch-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/104-03.b1.b1_wide-up-stretch-more-coins_1d`
Measure: `measure.py`
