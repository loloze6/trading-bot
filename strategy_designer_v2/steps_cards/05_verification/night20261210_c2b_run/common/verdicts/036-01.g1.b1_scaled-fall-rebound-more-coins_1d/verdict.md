---
plan: 036-01.g1.b1_scaled-fall-rebound-more-coins_1d
idea: 036-01.g1.b1_scaled-fall-rebound-more-coins
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2609 of 2609; 90 % needed).
Evidence:
- Main measure: t of slope of excess 3-day return on forecast: 2.47519; slope t, cases of a day summed: 2.47519 (threshold: confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2; at least 30 cases on distinct days)
- Supporting check: mean excess 3-day return > 0: 0.00456713, passed: True
- Counts: cases on distinct days: 485, cases: 1330
- Decided by: The slope's t is 2 or more and the mean excess 3-day return is above 0.
- Reading: A case is the first bet (forecast rise of at least 2 points from its lowest positive level since the last bet) in each 3-bar grid cell of a window whose bar is falling and agitated; the slope is OLS of excess return on forecast with a day-clustered standard error (each day's score contributions summed, G/(G-1) correction); the plan's 'fewer than 30 distinct days' is reported as not observable.
- Size: unusual move +0.46 % (t 0.97, the cases of one day together: 485 days) per case over 3 bars, 0.054 of the coin's usual move (8.81 %); normal drift in its direction +0.31 %, total +0.77 %; 1330 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/036-01.g1.b1_scaled-fall-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/common/backtests/036-01.g1.b1_scaled-fall-rebound-more-coins_1d`
Measure: `measure.py`
