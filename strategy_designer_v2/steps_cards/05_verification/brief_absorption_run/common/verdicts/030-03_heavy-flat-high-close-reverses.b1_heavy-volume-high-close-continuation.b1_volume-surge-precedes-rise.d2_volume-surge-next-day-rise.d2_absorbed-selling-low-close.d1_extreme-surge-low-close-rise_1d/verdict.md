---
plan: 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d1_extreme-surge-low-close-rise_1d
idea: 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d1_extreme-surge-low-close-rise
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess next-day return over bet bars (vs coin's mean daily return): 0.00107695; ordinary t of the mean: 2.55493 (threshold: confirm: mean > 0 with t >= 2 over >= 100 cases; reject: mean < 0 with t <= -2 over >= 100 cases)
- Supporting check: top fifth by forecast minus other four fifths, mean excess return (Welch t > 0): 2.67595, passed: True
- Counts: cases: 17801, top fifth cases: 3560, other cases: 14241
- Decided by: The mean excess next-day return is above 0 with t >= 2 over at least 100 cases, and the top fifth beats the other four fifths (Welch t > 0).
- Reading: Situation taken as the raw surge-times-low-close product being above 0 on a long (positive) forecast bar; cases are long bets (forecast rise >= 2 points from its lowest level since the last bet, from 0 after flat) with a next-day return inside the window; the top fifth is the floor(n/5) cases with the largest forecast (stable sort), the rest are the other four fifths.
- Size: unusual move +0.11 % (t 1.00, the cases of one day together: 2998 days) per case over 1 bars, 0.019 of the coin's usual move (5.44 %); normal drift in its direction +0.14 %, total +0.24 %; 17801 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d1_extreme-surge-low-close-rise_1d.md`
Record: `steps_cards/04_backtest/brief_absorption_run/common/backtests/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d2_absorbed-selling-low-close.d1_extreme-surge-low-close-rise_1d`
Measure: `measure.py`
