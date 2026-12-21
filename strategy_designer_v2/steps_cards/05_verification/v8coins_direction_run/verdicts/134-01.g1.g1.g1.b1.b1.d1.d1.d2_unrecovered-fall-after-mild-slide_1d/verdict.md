---
plan: 134-01.g1.g1.g1.b1.b1.d1.d1.d2_unrecovered-fall-after-mild-slide_1d
idea: 134-01.g1.g1.g1.b1.b1.d1.d1.d2_unrecovered-fall-after-mild-slide
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (111 of 111; 90 % needed).
Evidence:
- Main measure: mean short-direction unusual 10-day move (return minus coin's mean 10-day return): 0.0413779; t of the mean, same-day deviations summed: 2.22774 (threshold: confirm: mean > 0 with t >= 2 and larger-forecast half beats smaller half; reject: mean < 0 with t <= -2; minimum 30 cases and 30 distinct days)
- Supporting check: mean unusual move, larger |forecast| half minus smaller half (split at median): None, passed: False
- Counts: cases: 93, distinct days: 50
- Decided by: Inconclusive rule: confirming t but the supporting check failed.
- Reading: A case is the first short bet (forecast falling >= 2 points from its lowest short level since the last bet, reset at flat) in each 10-bar grid cell from each window's first row, needing 10 bars ahead in the window; the larger half is |forecast| strictly above the median, the smaller half at or below it; the clustered t uses a D/(D-1) correction over days.
- Size: unusual move +4.14 % (t 2.25, the cases of one day together: 50 days) per case over 10 bars, 0.279 of the coin's usual move (16.61 %); normal drift in its direction -0.47 %, total +3.67 %; 93 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.228 (not below 1), 93 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d1.d1.d2_unrecovered-fall-after-mild-slide_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.g1.g1.b1.b1.d1.d1.d2_unrecovered-fall-after-mild-slide_1d`
Measure: `measure.py`
