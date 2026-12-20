---
plan: 136-01.g1.e2_convex-scaled-fall-rebound_1d
idea: 136-01.g1.e2_convex-scaled-fall-rebound
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (942 of 942; 90 % needed).
Evidence:
- Main measure: mean excess 2-day return after forecast >= 5 in choppy agitated regime: 0.0177046; day-clustered t of the mean: 2.1105 (threshold: confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2; at least 30 distinct days with forecast >= 5)
- Supporting check: excess 2-day return, forecast >= 5 minus 0 < forecast < 5 (Welch t 2.329): 0.0181173, passed: True
- Counts: independent cases (distinct days) with forecast >= 5: 98, cases with forecast >= 5: 132, cases with 0 < forecast < 5: 341
- Decided by: The main measure's mean is above 0 with t >= 2 and the supporting check passes (difference above 0).
- Reading: Cases are bars at grid positions 0, 2, 4, ... of each window whose regime_trend is 'choppy' and regime_agitation is 'agitated', with a 2-bar return inside the window, minus the coin's mean 2-bar return on the same grid over all its windows; the main t is the day-clustered t (deviations summed per UTC day, with a G/(G-1) correction), and the supporting check passes when the high-minus-low mean difference is above 0.
- Size: unusual move +1.17 % (t 2.36, the cases of one day together: 236 days) per case over 2 bars, 0.159 of the coin's usual move (7.36 %); normal drift in its direction +0.30 %, total +1.46 %; 322 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (69 cases, 69 days)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/136-01.g1.e2_convex-scaled-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.g1.e2_convex-scaled-fall-rebound_1d`
Measure: `measure.py`
