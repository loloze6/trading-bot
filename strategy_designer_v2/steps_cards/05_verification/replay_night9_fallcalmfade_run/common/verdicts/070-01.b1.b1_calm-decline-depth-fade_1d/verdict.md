---
plan: 070-01.b1.b1_calm-decline-depth-fade_1d
idea: 070-01.b1.b1_calm-decline-depth-fade
fit: adapted
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (1239 of 1239; 90 % needed).
Evidence:
- Main measure: mean next-day short-side unusual move on case bars (return minus coin drift, sign flipped): 0.00230641; t with same-day cases as one: 1.1836 (threshold: confirm: positive with day-clustered t >= 2; reject: negative with t <= -2)
- Supporting check: deeper-minus-shallower mean unusual move (split at median |forecast|): 0.00585247, passed: True
- Counts: distinct case days: 460, cases: 1196
- Decided by: Inconclusive: the main measure's t lies between -2 and 2 and no reject rule is met.
- Reading: Situation computed from closes inside each window (recorded run_loss raw value used on the first three bars, whose prior closes are not recorded); cases are all forecast bets of >= 2 points on the short side with no further regime filter; the |forecast| split puts cases above the median in the deeper half and at or below it in the shallower half; the plan's 'fewer than 30 case days' rule is applied as not observable.
- Size: unusual move +0.23 % (t 1.18, the cases of one day together: 460 days) per case over 1 bars, 0.050 of the coin's usual move (4.82 %); normal drift in its direction -0.06 %, total +0.17 %; 1196 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.184 (not below 1), 460 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.b1.b1_calm-decline-depth-fade_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/common/backtests/070-01.b1.b1_calm-decline-depth-fade_1d`
Measure: `measure.py`
