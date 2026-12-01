---
plan: 070-01.b1.b1.b1_deep-calm-decline-relief-fade_1d
idea: 070-01.b1.b1.b1_deep-calm-decline-relief-fade
fit: exact
status: inconclusive
---
Situation check: 98 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (481 of 481; 90 % needed).
Evidence:
- Main measure: mean short-signed excess next-day return (next-day return minus coin's all-window mean daily return, sign flipped): 0.00581352; t of the mean, cases of one day pooled: 1.77496 (threshold: confirm: mean > 0 with t >= 2 (cases of one day pooled) and negative depth slope, at least 30 cases; reject: t <= -2 or depth slope positive with t >= 2)
- Supporting check: OLS slope of next-day return on run depth (negative required): -0.00417249, passed: True
- Counts: cases: 479, days: 221, cases with depth (slope): 479
- Decided by: Main t between -2 and 2 (or mean not positive) with no reject condition met.
- Reading: Situation bars are bars whose recorded raw 'depth' value (recomputed from prices only where missing) is >= 3 on an up close, with short side = forecast < 0; cases are mean_reversion bars with nonzero forecast and an in-window next close; the day-pooled t sums deviations per UTC day with a D/(D-1) correction; the slope test regresses the raw (unsigned) next-day return on the recorded depth by OLS; the plan's 'fewer than 30 cases' is treated as the minimum count (not observable).
- Size: unusual move +0.58 % (t 1.78, the cases of one day together: 221 days) per case over 1 bars, 0.126 of the coin's usual move (4.82 %); normal drift in its direction -0.05 %, total +0.53 %; 479 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.775 (not below 1), 479 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.b1.b1.b1_deep-calm-decline-relief-fade_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/common/backtests/070-01.b1.b1.b1_deep-calm-decline-relief-fade_1d`
Measure: `measure.py`
