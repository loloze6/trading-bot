---
plan: 047-01.b1_scaled-fall-rebound-more-coins_1d
idea: 047-01.b1_scaled-fall-rebound-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2609 of 2609; 90 % needed).
Evidence:
- Main measure: slope of the 3-bar excess return on the forecast: 0.00133145; slope t, day-clustered: 1.94528 (threshold: confirm if t >= 2 (with mean excess > 0); reject if t <= -2)
- Supporting check: mean 3-bar excess return of the cases: 0.00677009, passed: True
- Counts: cases: 786, distinct days: 245
- Decided by: The slope's t is between -2 and 2.
- Reading: Cases are grid bars (positions 0,3,6,... of each window) with regime_trend 'falling', regime_agitation 'agitated', forecast > 0 and a 3-bar return inside the window; the coin's mean is over its grid 3-bar returns of all windows; 'cases of one day summed together' is read as a day-clustered (CR1, G/(G-1)) standard error of the OLS slope; the plan's minimum of 100 cases and 60 days is applied as 'not observable'.
- Size: unusual move +0.46 % (t 0.97, the cases of one day together: 485 days) per case over 3 bars, 0.054 of the coin's usual move (8.81 %); normal drift in its direction +0.31 %, total +0.77 %; 1330 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.945 (not below 1), 786 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/047-01.b1_scaled-fall-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/common/backtests/047-01.b1_scaled-fall-rebound-more-coins_1d`
Measure: `measure.py`
