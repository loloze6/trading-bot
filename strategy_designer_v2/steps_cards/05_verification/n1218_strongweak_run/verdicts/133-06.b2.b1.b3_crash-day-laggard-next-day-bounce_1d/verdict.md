---
plan: 133-06.b2.b1.b3_crash-day-laggard-next-day-bounce_1d
idea: 133-06.b2.b1.b3_crash-day-laggard-next-day-bounce
fit: adapted
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean next-day excess return (vs coin's mean daily return) on forecast >= 10 cases: 0.00731475; day-clustered t: 2.83708 (threshold: confirm: mean > 0 with t >= 2 and supporting check passing; reject: mean < 0 with t <= -2)
- Supporting check: mean excess, forecast >= 10 minus in-regime 0 < forecast < 10: 0.00802105, passed: True
- Counts: distinct days among forecast >= 10 cases: 998, forecast >= 10 cases: 3037, 0 < forecast < 10 in-regime cases: 4253
- Decided by: The main mean is above 0 with a day-clustered t >= 2 and the supporting check passes.
- Reading: Raw component values are taken from last_history_value where recorded and recomputed from closes (mean one-day log move of the coin and its 11 other coins, inside the window) elsewhere; horizon 1 so every bar is a case; the coin's mean daily return is the mean of its 1-day returns pooled over all its windows; the supporting check's small group is bars with regime 'mean_reversion' and 0 < forecast < 10; the day-clustered t sums each UTC day's deviations from the mean across coins, with a G/(G-1) cluster correction; the plan's 30-day minimum leads to 'not observable' as the workflow prescribes.
- Size: unusual move +0.35 % (t 1.96, the cases of one day together: 1479 days) per case over 1 bars, 0.060 of the coin's usual move (5.56 %); normal drift in its direction +0.11 %, total +0.46 %; 4761 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.002344 on the check half (2022 onward) against +0.007315 on every window
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-06.b2.b1.b3_crash-day-laggard-next-day-bounce_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-06.b2.b1.b3_crash-day-laggard-next-day-bounce_1d`
Measure: `measure.py`
