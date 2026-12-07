---
plan: 110-01_old-peak-breakout-age-graded_1d
idea: 110-01_old-peak-breakout-age-graded
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (147 of 147; 90 % needed).
Evidence:
- Main measure: mean 20-bar excess return over holding on clearing-bar cases: 0.0642478; t of the mean, same-day cases summed: 1.47102 (threshold: confirm: mean > 0 with t >= 2 and older-minus-younger > 0; reject: mean < 0 with t <= -2)
- Supporting check: older-half minus younger-half mean excess (median peak age): 0.0799111, passed: True
- Counts: cases: 31, distinct days: 31
- Decided by: The t lies between -2 and 2 (or the sign and t do not meet a rule), which is inconclusive.
- Reading: Cases are bars where the forecast rises from <=0 to >0 (first window row counts from flat) with regime_trend 'rising' and regime_agitation 'calm', first case per 20-bar grid cell of each window, baseline from the non-overlapping grid of all the coin's windows, t with same-day deviations summed (cluster factor G/(G-1)), and the age split puts ages above the median in the older half and the rest in the younger.
- Size: unusual move +6.42 % (t 1.50, the cases of one day together: 31 days) per case over 20 bars, 0.333 of the coin's usual move (25.43 %); normal drift in its direction +3.71 %, total +10.13 %; 31 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.471 (not below 1), 31 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/110-01_old-peak-breakout-age-graded_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-01_old-peak-breakout-age-graded_1d`
Measure: `measure.py`
