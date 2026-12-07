---
plan: 036-02.g1_rising-agitated-scaled-rally-continuation_1d
idea: 036-02.g1_rising-agitated-scaled-rally-continuation
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2143 of 2143; 90 % needed).
Evidence:
- Main measure: mean excess 3-day forward return of grid cases (forecast > 0, rising agitated): 0.00427451; t of the mean, cases of one day summed: 0.724388 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess 3-day return on forecast: 0.000754757, passed: True
- Counts: cases: 707, distinct days: 355
- Decided by: Inconclusive rule: the t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.724 (below 1), 707 cases (30 needed).
- Reading: Situation bars are bars whose recorded raw scaled 3-day return is above 0 (recomputed from prices where not recorded) with a positive forecast; cases are grid bars (positions 0,3,6,... of each window) with forecast > 0, regime_trend 'rising' and regime_agitation 'agitated', and a 3-bar forward return inside the window; the coin's mean 3-day return is the mean over all its windows' grid bars; the t is mean over a day-clustered standard error (deviations from the mean summed per UTC day, with a G/(G-1) correction); the slope is the OLS slope of excess return on the forecast value.
- Size: unusual move +0.85 % (t 1.67, the cases of one day together: 385 days) per case over 3 bars, 0.109 of the coin's usual move (8.79 %); normal drift in its direction +0.41 %, total +1.26 %; 594 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.724 (below 1), 707 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/036-02.g1_rising-agitated-scaled-rally-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/036-02.g1_rising-agitated-scaled-rally-continuation_1d`
Measure: `measure.py`
