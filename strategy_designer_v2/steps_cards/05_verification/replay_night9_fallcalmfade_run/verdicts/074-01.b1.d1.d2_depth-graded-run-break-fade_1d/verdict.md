---
plan: 074-01.b1.d1.d2_depth-graded-run-break-fade_1d
idea: 074-01.b1.d1.d2_depth-graded-run-break-fade
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (834 of 834; 90 % needed).
Evidence:
- Main measure: mean next-bar return minus coin mean daily return, short direction, on forecast < 0 bars: 0.00841769; t of the mean, cases of one day summed: 3.50568 (threshold: confirm: mean > 0 with t >= 2 and supporting check passing; reject: t <= -2)
- Supporting check: excess short return, top half minus bottom half of |forecast|: 0.00859897, passed: True
- Counts: independent case-days: 426, cases: 827
- Decided by: The mean short-direction excess return is > 0 with t >= 2 and the top-half minus bottom-half difference is > 0 (confirm rule).
- Reading: Situation taken from closes inside each window (up close after >= 2 strictly lower closes in a row), active bars in a window's first 3 bars are left out of the agreement as undeterminable; t is the ordinary t of the per-day sums of the short-direction excess returns over case-days; top half of |forecast| is |forecast| above the pooled median, bottom half at or below it; the plan's fewer-than-30 case-days rule is applied as the minimum count (not observable).
- Size: unusual move +0.84 % (t 3.55, the cases of one day together: 422 days) per case over 1 bars, 0.170 of the coin's usual move (4.78 %); normal drift in its direction -0.12 %, total +0.72 %; 822 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.004635 on the check folds against +0.008418 on every fold
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/074-01.b1.d1.d2_depth-graded-run-break-fade_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/074-01.b1.d1.d2_depth-graded-run-break-fade_1d`
Measure: `measure.py`
