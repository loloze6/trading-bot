---
plan: 136-01.g1.e2_convex-scaled-fall-rebound_1d
idea: 136-01.g1.e2_convex-scaled-fall-rebound
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1568 of 1568; 90 % needed).
Evidence:
- Main measure: mean excess 2-day return after forecast >= 5 in choppy agitated regime: 0.0162371; day-clustered t of the mean: 2.15179 (threshold: confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2; at least 30 distinct days with forecast >= 5)
- Supporting check: excess 2-day return, forecast >= 5 minus 0 < forecast < 5 (Welch t 2.974): 0.0178136, passed: True
- Counts: independent cases (distinct days) with forecast >= 5: 132, cases with forecast >= 5: 209, cases with 0 < forecast < 5: 551
- Decided by: The main measure's mean is above 0 with t >= 2 and the supporting check passes (difference above 0).
- Reading: Cases are bars at grid positions 0, 2, 4, ... of each window whose regime_trend is 'choppy' and regime_agitation is 'agitated', with a 2-bar return inside the window, minus the coin's mean 2-bar return on the same grid over all its windows; the main t is the day-clustered t (deviations summed per UTC day, with a G/(G-1) correction), and the supporting check passes when the high-minus-low mean difference is above 0.
- Size: unusual move +1.22 % (t 2.71, the cases of one day together: 326 days) per case over 2 bars, 0.178 of the coin's usual move (7.29 %); normal drift in its direction +0.24 %, total +1.46 %; 526 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/136-01.g1.e2_convex-scaled-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/common/backtests/136-01.g1.e2_convex-scaled-fall-rebound_1d`
Measure: `measure.py`
