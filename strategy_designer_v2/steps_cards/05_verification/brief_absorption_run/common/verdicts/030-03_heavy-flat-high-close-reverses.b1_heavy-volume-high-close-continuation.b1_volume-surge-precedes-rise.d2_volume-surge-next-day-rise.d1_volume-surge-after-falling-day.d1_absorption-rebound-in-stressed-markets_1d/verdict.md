---
plan: 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.d1_absorption-rebound-in-stressed-markets_1d
idea: 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.d1_absorption-rebound-in-stressed-markets
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean next-day excess return: 0.00275075; t of the weighted mean over cases: 5.56311 (threshold: confirm: above 0 with t >= 2 and supporting check passes; reject: below 0 with t <= -2)
- Supporting check: top-third minus bottom-third mean excess return: 0.00559235, passed: True
- Counts: cases with forecast > 0: 25694
- Decided by: The weighted mean excess return is above 0 with t >= 2 and the top-third minus bottom-third difference is above 0.
- Reading: The situation holds on bars where the component's raw value (fall x volume ratio x volatility ratio) is above 0, falling back to a price fall when it is missing, on the long side; the t of the weighted mean is the ordinary t of the per-case values forecast x excess / mean forecast; the top and bottom thirds are the n//3 cases with the highest and lowest forecast; the 300-case minimum gives 'not observable'.
- Size: unusual move +0.06 % (t 0.48, the cases of one day together: 2410 days) per case over 1 bars, 0.010 of the coin's usual move (5.34 %); normal drift in its direction +0.12 %, total +0.18 %; 14939 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.d1_absorption-rebound-in-stressed-markets_1d.md`
Record: `steps_cards/04_backtest/brief_absorption_run/common/backtests/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.d1_absorption-rebound-in-stressed-markets_1d`
Measure: `measure.py`
