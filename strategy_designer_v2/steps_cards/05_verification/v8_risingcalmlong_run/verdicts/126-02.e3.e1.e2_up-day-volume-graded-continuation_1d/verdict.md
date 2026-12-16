---
plan: 126-02.e3.e1.e2_up-day-volume-graded-continuation_1d
idea: 126-02.e3.e1.e2_up-day-volume-graded-continuation
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (689 of 689; 90 % needed).
Evidence:
- Main measure: 5-bar excess return over drift, bets minus zero-forecast up days: 0.0215042; Welch t: 2.28205 (threshold: confirm: difference > 0 with Welch t >= 2; reject: difference < 0 with Welch t <= -2)
- Supporting check: cases' mean 5-bar return minus coin drift (t, cases of one day summed): 0.0174733, passed: False
- Counts: cases: 326, zero-forecast up days: 504, case days: 249
- Decided by: The main measure meets the confirm rule but the supporting check does not reach t >= 2.
- Reading: Cases are long bets (forecast rise of at least 2 points from its lowest level since the last bet) on up days in the rising calm regime read from the record's columns, the control is up days in that regime with forecast 0, each group taking the first qualifying bar of each 5-bar grid cell per window; the drift is each coin's mean non-overlapping 5-bar return over all its windows; the supporting t is the t of the per-day sums of the cases' excess returns; fewer than 30 cases in a group is 'not observable'; the confirm rule is tested before the reject rule.
- Size: unusual move +1.70 % (t 1.81, the cases of one day together: 250 days) per case over 5 bars, 0.137 of the coin's usual move (11.88 %); normal drift in its direction +0.98 %, total +2.67 %; 326 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.282 (not below 1), 249 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/126-02.e3.e1.e2_up-day-volume-graded-continuation_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/126-02.e3.e1.e2_up-day-volume-graded-continuation_1d`
Measure: `measure.py`
