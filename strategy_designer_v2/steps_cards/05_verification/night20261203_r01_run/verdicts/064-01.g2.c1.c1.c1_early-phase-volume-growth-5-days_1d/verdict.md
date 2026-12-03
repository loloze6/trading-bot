---
plan: 064-01.g2.c1.c1.c1_early-phase-volume-growth-5-days_1d
idea: 064-01.g2.c1.c1.c1_early-phase-volume-growth-5-days
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1713 of 1713; 90 % needed).
Evidence:
- Main measure: slope of excess 5-bar return on forecast, day-clustered: 8.43625e-05; day-clustered OLS slope t: 0.117873 (threshold: confirm if t >= 2 with supporting check passing; reject if t <= -2; fewer than 30 independent cases is not decidable)
- Supporting check: mean of (forecast/10) x excess 5-bar return > 0: 0.000955851, passed: True
- Counts: independent cases (days): 177, cases: 337
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.118 (below 1), 177 cases (30 needed).
- Reading: Situation bars are the detector's 'trending' slot (its age components are not recorded and need 200+ bars of warm-up), on the side opposite to the sign of the raw log volume ratio; cases are grid bars 0,5,10,... of each window with nonzero forecast and a full 5-bar return inside the window; the coin's mean 5-bar return uses every grid bar of all its windows; the slope's t is OLS with intercept and CR1 standard errors clustered by UTC day; 'independent cases' is the number of distinct days the cases fall on, and the plan's 'fewer than 30' rule is applied as a minimum count (not observable).
- Size: unusual move +0.49 % (t 0.54, the cases of one day together: 165 days) per case over 5 bars, 0.030 of the coin's usual move (11.24 %); normal drift in its direction +0.21 %, total +0.69 %; 190 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.118 (below 1), 177 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c1.c1_early-phase-volume-growth-5-days_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c1.c1.c1_early-phase-volume-growth-5-days_1d`
Measure: `measure.py`
