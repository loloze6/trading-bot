---
plan: 133-03.g1_day-turn-move-reverses_1h
idea: 133-03.g1_day-turn-move-reverses
fit: exact
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of 8-bar excess return on forecast (day-clustered t): 8.99895e-05; day-clustered t of the slope: 2.16142 (threshold: confirm: slope > 0 with t >= 2 and larger half above smaller half; reject: slope < 0 with t <= -2, or larger half below smaller with Welch t <= -2)
- Supporting check: larger-|forecast| half minus smaller half, mean directional excess 8-bar return: 0.00064286, passed: True
- Counts: distinct days with cases: 3524, cases: 28121, larger-half cases: 14060, smaller-half cases: 14061
- Decided by: Confirm rule: the slope is positive with t >= 2 and the larger half's mean directional excess return is above the smaller half's.
- Reading: Situation bars are those whose next hourly bar starts at 00:00 UTC, the expected side is minus the sign of the recorded raw scaled 4-bar move (price 4-bar return where unrecorded); the slope's t is clustered by the UTC day the case's close falls on (CR1 correction), the halves are |forecast| above the median versus at or below it, the size check's Welch t is on per-case directional excess returns, and the 500-day minimum counts distinct days of cases with an 8-bar outcome inside their window.
- Size: unusual move +0.13 % (t 3.44, the cases of one day together: 3542 days) per case over 8 bars, 0.041 of the coin's usual move (3.11 %); normal drift in its direction -0.00 %, total +0.13 %; 23565 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +2.377e-05 on the check half (2022 onward) against +8.999e-05 on every window
Plan: `steps_cards/03_test_plan/n1217_hour_run/plans/133-03.g1_day-turn-move-reverses_1h.md`
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-03.g1_day-turn-move-reverses_1h`
Measure: `measure.py`
