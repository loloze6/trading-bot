---
plan: 036-01.g1.b1_scaled-fall-rebound-more-coins_1d
idea: 036-01.g1.b1_scaled-fall-rebound-more-coins
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1396 of 1396; 90 % needed).
Evidence:
- Main measure: t of slope of excess 3-day return on forecast: 2.31726; slope t, cases of a day summed: 2.31726 (threshold: confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2; at least 30 cases on distinct days)
- Supporting check: mean excess 3-day return > 0: 0.0042684, passed: True
- Counts: cases on distinct days: 374, cases: 718
- Decided by: The slope's t is 2 or more and the mean excess 3-day return is above 0.
- Reading: A case is the first bet (forecast rise of at least 2 points from its lowest positive level since the last bet) in each 3-bar grid cell of a window whose bar is falling and agitated; the slope is OLS of excess return on forecast with a day-clustered standard error (each day's score contributions summed, G/(G-1) correction); the plan's 'fewer than 30 distinct days' is reported as not observable.
- Size: unusual move +0.43 % (t 0.86, the cases of one day together: 374 days) per case over 3 bars, 0.051 of the coin's usual move (8.71 %); normal drift in its direction +0.23 %, total +0.66 %; 718 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +2.001 on the check half (2022 onward) against +2.317 on every window
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/036-01.g1.b1_scaled-fall-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/036-01.g1.b1_scaled-fall-rebound-more-coins_1d`
Measure: `measure.py`
