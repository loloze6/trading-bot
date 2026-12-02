---
plan: 070-01.g1.d1_deep-slide-calm-run-break-fade_1d
idea: 070-01.g1.d1_deep-slide-calm-run-break-fade
fit: adapted
status: inconclusive
---
Situation check: 94 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (286 of 286; 90 % needed).
Evidence:
- Main measure: mean short-side next-day return minus the coin's mean daily return, on case bars: 0.00433207; t of the mean, cases on the same day summed: 1.03429 (threshold: confirm: mean > 0 with t >= 2.0 over >= 30 case-days; reject: mean < 0 with t <= -2.0 over >= 30 case-days)
- Supporting check: mean excess of upper |forecast| half minus lower half: None, passed: False
- Counts: case-days: 148, cases: 286
- Decided by: t between -2.0 and 2.0 over at least 30 case-days
- Reading: Cases are bars where the short forecast rises at least 2 points above its lowest level since the last case (reset at flat), the coin mean is over all its windows' daily returns, the upper half is |forecast| strictly above the median and the lower half at or below it, and z20 (std ddof 1) is recomputed from the window's closes, falling back to the recorded regime or the raw component where fewer than 20 prior bars exist.
- Size: unusual move +0.43 % (t 1.04, the cases of one day together: 148 days) per case over 1 bars, 0.109 of the coin's usual move (4.82 %); normal drift in its direction -0.04 %, total +0.39 %; 286 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.034 (not below 1), 148 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.g1.d1_deep-slide-calm-run-break-fade_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/common/backtests/070-01.g1.d1_deep-slide-calm-run-break-fade_1d`
Measure: `measure.py`
