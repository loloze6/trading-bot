---
plan: 070-01.b1.b1_calm-decline-depth-fade_1d
idea: 070-01.b1.b1_calm-decline-depth-fade
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (839 of 839; 90 % needed).
Evidence:
- Main measure: mean next-day short-side unusual move on case bars (return minus coin drift, sign flipped): 0.00747243; t with same-day cases as one: 2.65385 (threshold: confirm: positive with day-clustered t >= 2; reject: negative with t <= -2)
- Supporting check: deeper-minus-shallower mean unusual move (split at median |forecast|): 0.00761548, passed: True
- Counts: distinct case days: 367, cases: 805
- Decided by: Confirm: the main measure is positive with t >= 2 and the deeper-minus-shallower difference is above 0.
- Reading: Situation computed from closes inside each window (recorded run_loss raw value used on the first three bars, whose prior closes are not recorded); cases are all forecast bets of >= 2 points on the short side with no further regime filter; the |forecast| split puts cases above the median in the deeper half and at or below it in the shallower half; the plan's 'fewer than 30 case days' rule is applied as not observable.
- Size: unusual move +0.75 % (t 2.66, the cases of one day together: 367 days) per case over 1 bars, 0.149 of the coin's usual move (5.13 %); normal drift in its direction -0.12 %, total +0.63 %; 805 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.003816 on the check folds against +0.007472 on every fold
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.b1.b1_calm-decline-depth-fade_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/070-01.b1.b1_calm-decline-depth-fade_1d`
Measure: `measure.py`
