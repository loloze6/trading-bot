---
plan: 077-03.g1.b1.d1_choppy-agitated-two-sided-close-fade_1d
idea: 077-03.g1.b1.d1_choppy-agitated-two-sided-close-fade
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: t of the daily mean of forecast/10-weighted drift-adjusted next-day returns: 0.00706876; t of the mean over days: 2.5981 (threshold: confirm if t >= 2 with supporting check passing; reject if t <= -2)
- Supporting check: top-third minus bottom-third |forecast| mean drift-adjusted next-day return in forecast direction: 0.00772413, passed: True
- Counts: cases: 2691, distinct days: 1324
- Decided by: The main t is 2 or more and the top-third minus bottom-third difference is above 0.
- Reading: Profile bars are those whose recorded regime is the config's strategy regime 'unknown' (not 'chop'), the expected side is the opposite sign of the close's off-mid distance (raw value, prices where missing), cases are all active bars with a next bar in the window, days are UTC calendar days, and thirds are the lowest and highest n//3 cases ranked by |forecast| with unweighted means.
- Size: unusual move +0.47 % (t 2.92, the cases of one day together: 912 days) per case over 1 bars, 0.104 of the coin's usual move (4.79 %); normal drift in its direction -0.01 %, total +0.46 %; 1525 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night9_fallcalmwide_run/plans/077-03.g1.b1.d1_choppy-agitated-two-sided-close-fade_1d.md`
Record: `steps_cards/04_backtest/night9_fallcalmwide_run/common/backtests/077-03.g1.b1.d1_choppy-agitated-two-sided-close-fade_1d`
Measure: `measure.py`
