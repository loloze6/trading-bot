---
plan: 134-01.g1.b1.g1.d1.d2.b2_sharper-unbounced-fall-deeper-slide_1d
idea: 134-01.g1.b1.g1.d1.d2.b2_sharper-unbounced-fall-deeper-slide
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (171 of 171; 90 % needed).
Evidence:
- Main measure: slope of short-signed drift-adjusted 20-bar return on fall size in usual moves: 0.0704095; OLS slope t, clustered by day: 1.40781 (threshold: confirm: slope > 0 with day-clustered t >= 2 and mean unusual move > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean short-signed unusual move > 0: 0.0464482, passed: True
- Counts: cases: 122, cases on distinct days: 68
- Decided by: Inconclusive: the slope's t is between -2 and 2.
- Reading: Situation bars recomputed as fall (recorded sharp_fall raw value, else recomputed from closes with ddof-1 std) <= -2 and close below the close two bars earlier, bars whose situation cannot be evaluated inside the window are left out of the agreement; cases are the first short bet (forecast deepening by >= 2 points from its lowest level since the last bet) per coin per 20-bar grid cell counted from each window's first row, the coin's drift is the mean of its non-overlapping 20-bar returns on that same grid over all its windows, the slope is OLS with CR1 standard errors clustered by calendar day, and the plan's 'fewer than 30 cases on distinct days' is applied as the minimum count giving 'not observable'.
- Size: unusual move +4.64 % (t 2.05, the cases of one day together: 68 days) per case over 20 bars, 0.183 of the coin's usual move (23.80 %); normal drift in its direction -1.66 %, total +2.98 %; 122 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.408 (not below 1), 68 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1.d1.d2.b2_sharper-unbounced-fall-deeper-slide_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1.d1.d2.b2_sharper-unbounced-fall-deeper-slide_1d`
Measure: `measure.py`
