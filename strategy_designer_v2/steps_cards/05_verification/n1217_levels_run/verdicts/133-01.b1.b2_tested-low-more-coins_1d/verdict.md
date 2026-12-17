---
plan: 133-01.b1.b2_tested-low-more-coins_1d
idea: 133-01.b1.b2_tested-low-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (1142 of 1142; 90 % needed).
Evidence:
- Main measure: mean short-side unusual 5-day move per case: 0.00303386; t of the mean, cases of a day summed: 0.564148 (threshold: confirm: mean > 0 with t >= 2 and check > 0; reject: mean < 0 with t <= -2)
- Supporting check: large-half minus small-half mean unusual move (median |forecast| split): None, passed: False
- Counts: distinct case days: 356, cases: 481
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.564 (below 1), 356 cases (30 needed).
- Reading: Cases are the forecast's short-side bets (a rise of |forecast| of at least 2 points from its lowest level since the last bet) on bars whose regime_trend is 'falling', the first per 5-bar grid cell of each window; the t clusters case deviations by day with a G/(G-1) correction; the larger-forecast half is |forecast| above the median, the smaller half at or below it.
- Size: unusual move +0.30 % (t 0.56, the cases of one day together: 356 days) per case over 5 bars, 0.015 of the coin's usual move (11.99 %); normal drift in its direction -0.54 %, total -0.24 %; 481 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.564 (below 1), 356 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-01.b1.b2_tested-low-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-01.b1.b2_tested-low-more-coins_1d`
Measure: `measure.py`
