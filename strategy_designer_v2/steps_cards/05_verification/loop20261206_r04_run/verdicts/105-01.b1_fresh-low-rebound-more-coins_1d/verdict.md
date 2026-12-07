---
plan: 105-01.b1_fresh-low-rebound-more-coins_1d
idea: 105-01.b1_fresh-low-rebound-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2733 of 2733; 90 % needed).
Evidence:
- Main measure: day-clustered t of slope of 5-day excess return on forecast: 0.00156387; day-clustered t of slope: 1.31667 (threshold: confirm: slope t >= 2 with top third minus bottom third > 0; reject: slope t <= -2)
- Supporting check: top third minus bottom third mean 5-day excess return: 0.0221175, passed: True
- Counts: grid cases: 526, distinct days: 179
- Decided by: The slope's t is between -2 and 2.
- Reading: Grid = window rows 0,5,10,... with a full 5-bar forward return; coin mean = mean of all its grid 5-day returns over all windows; slope t uses a day-clustered (cases of a day summed) standard error with G/(G-1) correction; thirds by average percentile rank of the forecast (top > 2/3, bottom <= 1/3); the plan's 'below the minimum counts' is reported as not observable.
- Size: unusual move -0.76 % (t -0.75, the cases of one day together: 124 days) per case over 5 bars, -0.066 of the coin's usual move (11.92 %); normal drift in its direction +0.62 %, total -0.15 %; 174 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.317 (not below 1), 526 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/105-01.b1_fresh-low-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/105-01.b1_fresh-low-rebound-more-coins_1d`
Measure: `measure.py`
