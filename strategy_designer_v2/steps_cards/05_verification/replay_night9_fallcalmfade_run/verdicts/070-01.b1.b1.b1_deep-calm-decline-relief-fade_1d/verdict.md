---
plan: 070-01.b1.b1.b1_deep-calm-decline-relief-fade_1d
idea: 070-01.b1.b1.b1_deep-calm-decline-relief-fade
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (303 of 303; 90 % needed).
Evidence:
- Main measure: mean short-signed excess next-day return (next-day return minus coin's all-window mean daily return, sign flipped): 0.0140974; t of the mean, cases of one day pooled: 2.54571 (threshold: confirm: mean > 0 with t >= 2 (cases of one day pooled) and negative depth slope, at least 30 cases; reject: t <= -2 or depth slope positive with t >= 2)
- Supporting check: OLS slope of next-day return on run depth (negative required): -0.0059617, passed: True
- Counts: cases: 302, days: 157, cases with depth (slope): 302
- Decided by: Mean short-signed excess next-day return > 0 with t >= 2, negative depth slope, and at least 30 cases.
- Reading: Situation bars are bars whose recorded raw 'depth' value (recomputed from prices only where missing) is >= 3 on an up close, with short side = forecast < 0; cases are mean_reversion bars with nonzero forecast and an in-window next close; the day-pooled t sums deviations per UTC day with a D/(D-1) correction; the slope test regresses the raw (unsigned) next-day return on the recorded depth by OLS; the plan's 'fewer than 30 cases' is treated as the minimum count (not observable).
- Size: unusual move +1.41 % (t 2.55, the cases of one day together: 157 days) per case over 1 bars, 0.299 of the coin's usual move (5.13 %); normal drift in its direction -0.12 %, total +1.29 %; 302 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.008649 on the check folds against +0.0141 on every fold
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.b1.b1.b1_deep-calm-decline-relief-fade_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/070-01.b1.b1.b1_deep-calm-decline-relief-fade_1d`
Measure: `measure.py`
