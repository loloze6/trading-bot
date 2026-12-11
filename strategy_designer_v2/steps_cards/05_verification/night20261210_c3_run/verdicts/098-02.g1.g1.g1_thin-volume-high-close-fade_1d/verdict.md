---
plan: 098-02.g1.g1.g1_thin-volume-high-close-fade_1d
idea: 098-02.g1.g1.g1_thin-volume-high-close-fade
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1342 of 1342; 90 % needed).
Evidence:
- Main measure: mean short-side unusual 2-bar move of forecast<0 cases (non-overlapping grid): 0.00758621; t of the mean, cases of one day pooled (day-clustered): 2.44933 (threshold: t >= 2 confirms (with supporting check > 0), t <= -2 rejects, with at least 30 case-days)
- Supporting check: unusual move of larger-|forecast| half minus smaller-|forecast| half: -0.00155154, passed: False
- Counts: case-days: 376, cases: 659
- Decided by: t >= 2 but the supporting check is at or below 0 (or undefined), which is inconclusive.
- Reading: Cases are grid bars (positions 0,2,4,... of each window with a full 2-bar return) with forecast < 0, the coin's drift is the mean 2-bar return over all its grid points in all windows, t pools a day's cases by summing their deviations per UTC day, and the median split puts |forecast| above the median in the larger half and at or below it in the smaller half.
- Size: unusual move +0.70 % (t 2.65, the cases of one day together: 572 days) per case over 2 bars, 0.105 of the coin's usual move (7.25 %); normal drift in its direction -0.33 %, total +0.36 %; 942 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.449 (not below 1), 376 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/098-02.g1.g1.g1_thin-volume-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/098-02.g1.g1.g1_thin-volume-high-close-fade_1d`
Measure: `measure.py`
