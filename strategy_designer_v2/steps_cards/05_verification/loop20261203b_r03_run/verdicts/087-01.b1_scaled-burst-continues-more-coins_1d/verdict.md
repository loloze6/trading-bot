---
plan: 087-01.b1_scaled-burst-continues-more-coins_1d
idea: 087-01.b1_scaled-burst-continues-more-coins
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1427 of 1427; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 3-bar forward return of positive-forecast grid cases: 0.00676176; t of forecast-weighted mean, cases of one day clustered: 0.609372 (threshold: confirm: > 0 with day-clustered t >= 2; reject: < 0 with t <= -2; else inconclusive)
- Supporting check: mean excess 3-bar return, upper half minus lower half of positive forecasts (median split): 0.014592, passed: True
- Counts: positive-forecast grid cases: 464, days: 235
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.609 (below 1), 464 cases (30 needed).
- Reading: Situation checked as a positive raw 3-day scaled return (recomputed from closes where the component is not recorded) with a positive forecast, regime left to code; cases are forecast>0 bars on each window's grid at rows 0,3,6,... with a full 3-bar forward return, the coin mean is over all its grid returns in all windows, 'independent cases' is the count of such grid cases, the t clusters weighted deviations by UTC day, and the median split puts forecast > median in the upper half and forecast <= median in the lower half.
- Size: unusual move +0.21 % (t 0.32, the cases of one day together: 220 days) per case over 3 bars, 0.030 of the coin's usual move (8.25 %); normal drift in its direction +0.33 %, total +0.54 %; 308 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.609 (below 1), 464 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/087-01.b1_scaled-burst-continues-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/087-01.b1_scaled-burst-continues-more-coins_1d`
Measure: `measure.py`
