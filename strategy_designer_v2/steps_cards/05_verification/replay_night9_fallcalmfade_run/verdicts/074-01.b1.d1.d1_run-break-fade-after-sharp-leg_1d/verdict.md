---
plan: 074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d
idea: 074-01.b1.d1.d1_run-break-fade-after-sharp-leg
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (566 of 566; 90 % needed).
Evidence:
- Main measure: mean short-side unusual next-day move on bars with forecast below -2: 0.010742; t of the mean, cases of one day pooled: 3.18114 (threshold: confirm: mean > 0 with t >= 2 and supporting check passing; reject: t <= -2; at least 50 cases on at least 50 distinct days)
- Supporting check: top-half minus bottom-half mean unusual move by |forecast|: 0.0128091, passed: True
- Counts: cases: 497, distinct days: 277
- Decided by: The mean short-side unusual move is above 0 with a t of 2 or more and the supporting check passes.
- Reading: The run is read from closes inside the window (strict down/up closes), active bars without 3 prior closes are left out of the agreement share; the coin's mean daily return is over all its windows' 1-bar returns, every bar is a case on the 1-bar grid, the t pools cases of the same UTC day (summed deviations, G/(G-1) correction), the median split puts |forecast| above the median in the top half and the rest in the bottom half (an empty half fails the check), and the plan's 'fewer is inconclusive' minimum is reported as not observable per the workflow.
- Size: unusual move +1.07 % (t 3.19, the cases of one day together: 277 days) per case over 1 bars, 0.223 of the coin's usual move (4.78 %); normal drift in its direction -0.12 %, total +0.95 %; 497 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.006463 on the check folds against +0.01074 on every fold
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d`
Measure: `measure.py`
