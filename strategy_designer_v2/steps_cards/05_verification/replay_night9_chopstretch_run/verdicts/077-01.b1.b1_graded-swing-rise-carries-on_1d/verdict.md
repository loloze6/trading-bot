---
plan: 077-01.b1.b1_graded-swing-rise-carries-on_1d
idea: 077-01.b1.b1_graded-swing-rise-carries-on
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2218 of 2218; 90 % needed).
Evidence:
- Main measure: slope of 7-bar unusual move (forward return minus drift) on forecast, in-profile grid bars: 0.00106129; t with deviations summed per day: 1.13898 (threshold: confirm: slope > 0 with t >= 2 (and supporting mean > 0); reject: slope < 0 with t <= -2)
- Supporting check: mean unusual 7-bar move over grid cases with forecast > 0 above 0: 0.0022969, passed: True
- Counts: grid cases with forecast > 0: 301, distinct days of grid cases with forecast > 0: 122, in-profile grid cases: 587
- Decided by: The slope's t is between -2 and 2.
- Reading: The slope is an OLS fit with intercept over all in-profile grid bars (regime_trend 'choppy' and regime_agitation 'calm', forecast 0 included), the drift is the coin's mean 7-bar return on the non-overlapping grid of all its windows, the per-day clustered variance carries a G/(G-1) correction, and a missed minimum count gives 'not observable'.
- Size: unusual move +0.44 % (t 0.52, the cases of one day together: 241 days) per case over 7 bars, 0.031 of the coin's usual move (12.93 %); normal drift in its direction +0.94 %, total +1.38 %; 374 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.139 (not below 1), 122 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_chopstretch_run/plans/077-01.b1.b1_graded-swing-rise-carries-on_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/backtests/077-01.b1.b1_graded-swing-rise-carries-on_1d`
Measure: `measure.py`
