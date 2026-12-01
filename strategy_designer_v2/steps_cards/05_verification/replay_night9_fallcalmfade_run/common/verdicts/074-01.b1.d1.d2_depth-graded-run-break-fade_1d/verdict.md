---
plan: 074-01.b1.d1.d2_depth-graded-run-break-fade_1d
idea: 074-01.b1.d1.d2_depth-graded-run-break-fade
fit: adapted
status: inconclusive
---
Situation check: 98 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (2883 of 2883; 90 % needed).
Evidence:
- Main measure: mean next-bar return minus coin mean daily return, short direction, on forecast < 0 bars: 0.00334612; t of the mean, cases of one day summed: 1.76592 (threshold: confirm: mean > 0 with t >= 2 and supporting check passing; reject: t <= -2)
- Supporting check: excess short return, top half minus bottom half of |forecast|: 0.000802667, passed: True
- Counts: independent case-days: 784, cases: 2865
- Decided by: The t lies between -2 and 2 (inconclusive rule).
- Reading: Situation taken from closes inside each window (up close after >= 2 strictly lower closes in a row), active bars in a window's first 3 bars are left out of the agreement as undeterminable; t is the ordinary t of the per-day sums of the short-direction excess returns over case-days; top half of |forecast| is |forecast| above the pooled median, bottom half at or below it; the plan's fewer-than-30 case-days rule is applied as the minimum count (not observable).
- Size: unusual move +0.34 % (t 1.76, the cases of one day together: 775 days) per case over 1 bars, 0.069 of the coin's usual move (5.21 %); normal drift in its direction -0.09 %, total +0.25 %; 2848 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.766 (not below 1), 784 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/074-01.b1.d1.d2_depth-graded-run-break-fade_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/common/backtests/074-01.b1.d1.d2_depth-graded-run-break-fade_1d`
Measure: `measure.py`
