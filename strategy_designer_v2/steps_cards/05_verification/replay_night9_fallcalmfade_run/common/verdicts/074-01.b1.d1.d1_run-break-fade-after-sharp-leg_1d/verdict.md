---
plan: 074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d
idea: 074-01.b1.d1.d1_run-break-fade-after-sharp-leg
fit: exact
status: inconclusive
---
Situation check: 98 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (2046 of 2046; 90 % needed).
Evidence:
- Main measure: mean short-side unusual next-day move on bars with forecast below -2: 0.00284175; t of the mean, cases of one day pooled: 1.14864 (threshold: confirm: mean > 0 with t >= 2 and supporting check passing; reject: t <= -2; at least 50 cases on at least 50 distinct days)
- Supporting check: top-half minus bottom-half mean unusual move by |forecast|: 0.00812265, passed: True
- Counts: cases: 1812, distinct days: 544
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: The run is read from closes inside the window (strict down/up closes), active bars without 3 prior closes are left out of the agreement share; the coin's mean daily return is over all its windows' 1-bar returns, every bar is a case on the 1-bar grid, the t pools cases of the same UTC day (summed deviations, G/(G-1) correction), the median split puts |forecast| above the median in the top half and the rest in the bottom half (an empty half fails the check), and the plan's 'fewer is inconclusive' minimum is reported as not observable per the workflow.
- Size: unusual move +0.28 % (t 1.15, the cases of one day together: 544 days) per case over 1 bars, 0.061 of the coin's usual move (5.21 %); normal drift in its direction -0.08 %, total +0.20 %; 1812 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.149 (not below 1), 1812 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/common/backtests/074-01.b1.d1.d1_run-break-fade-after-sharp-leg_1d`
Measure: `measure.py`
