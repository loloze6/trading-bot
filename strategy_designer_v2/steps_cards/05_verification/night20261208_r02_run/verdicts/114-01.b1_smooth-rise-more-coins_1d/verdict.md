---
plan: 114-01.b1_smooth-rise-more-coins_1d
idea: 114-01.b1_smooth-rise-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: cluster-by-date OLS slope t of 14-bar excess return on forecast: 0.00265488; slope t, SE clustered by date: 1.77875 (threshold: confirm if t >= 2 and top-minus-bottom third > 0; reject if t <= -2)
- Supporting check: top-third minus bottom-third mean excess 14-bar return (forecast > 0): 0.0490047, passed: True
- Counts: cases: 2152, cases with a forecast above 0: 1044, distinct dates of cases with a forecast above 0: 222
- Decided by: The slope's t lies between -2 and 2.
- Reading: Cases are grid bars 0,14,28,... of each window with a full 14-bar forward return in the window, the coin's mean is the mean of those grid returns over all its windows, same-date grouping is a date-clustered (CR1) OLS standard error, thirds are the floor(n/3) lowest and highest forecasts, and the plan's 'inconclusive' for too few cases is reported as 'not observable'.
- Size: unusual move +2.14 % (t 1.98, the cases of one day together: 630 days) per case over 14 bars, 0.082 of the coin's usual move (20.26 %); normal drift in its direction +2.59 %, total +4.73 %; 1093 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.779 (not below 1), 222 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-01.b1_smooth-rise-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01.b1_smooth-rise-more-coins_1d`
Measure: `measure.py`
