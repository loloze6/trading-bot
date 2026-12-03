---
plan: 103-02_wide-down-day-rise_1d
idea: 103-02_wide-down-day-rise
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (664 of 664; 90 % needed).
Evidence:
- Main measure: mean excess 5-bar return of the cases over holding: -0.000186044; t of the mean, cases of one day as one: -0.0226738 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; else inconclusive)
- Supporting check: slope of 5-bar excess return on forecast size: 0.00050562, passed: True
- Counts: cases: 370, different days: 232
- Decided by: The t of the mean excess 5-bar return lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.023 (below 1), 370 cases (30 needed).
- Reading: The situation is checked on active bars where the 1-day return (prior close in the same window) and the range expansion (recorded wide_day raw value, recomputed from high-low over 21 bars when missing) can be evaluated; a case is the first bet (forecast rise of at least 2 points on its side from its lowest level since the last bet) in each 5-bar grid cell of each window, its excess return is its 5-bar return minus the coin's mean 5-bar return on the non-overlapping grid of all its windows, the t clusters cases by calendar day, the slope is OLS of excess return on the forecast at the case, and unmet minimum counts give 'not observable'.
- Size: unusual move -0.02 % (t -0.02, the cases of one day together: 232 days) per case over 5 bars, -0.010 of the coin's usual move (11.34 %); normal drift in its direction +0.51 %, total +0.49 %; 370 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.023 (below 1), 370 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02_wide-down-day-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-02_wide-down-day-rise_1d`
Measure: `measure.py`
