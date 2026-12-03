---
plan: 100-01_scaled-fall-weeks-decline_1d
idea: 100-01_scaled-fall-weeks-decline
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1421 of 1421; 90 % needed).
Evidence:
- Main measure: mean short-side unusual 20-bar move per bet (fraction): -0.0166453; t of the mean, cases of one day summed: -0.554279 (threshold: confirm: mean > 0 with day-clustered t >= 2 and slope > 0 with t >= 1; reject: mean < 0 with t <= -2, or slope < 0 with t <= -2; at least 30 separate days with cases)
- Supporting check: OLS slope of short-side unusual move on forecast size (t shown): -1.0246, passed: False
- Counts: separate days with cases: 119, cases: 171
- Decided by: Inconclusive rule: the t of the mean short-side unusual move lies between -2 and 2 and the slope does not reject. No effect (common/verdicts.md): t in the idea's direction -0.554 (below 1), 119 cases (30 needed).
- Reading: Cases are the first short-side bet (forecast falling by >= 2 points from its lowest short level since the last bet, reset at flat or long) in each 20-bar grid cell counted from each window's first row, dropped when the 20-bar return leaves the window; drift is the coin's mean non-overlapping 20-bar return over all its windows; the main t clusters deviations by UTC day with a D/(D-1) correction; the slope is ordinary least squares of the unusual move on |forecast| with its ordinary t.
- Size: unusual move -1.66 % (t -0.56, the cases of one day together: 119 days) per case over 20 bars, 0.015 of the coin's usual move (21.32 %); normal drift in its direction -2.86 %, total -4.53 %; 171 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.554 (below 1), 119 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/100-01_scaled-fall-weeks-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/100-01_scaled-fall-weeks-decline_1d`
Measure: `measure.py`
