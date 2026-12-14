---
plan: 132-01_sharp-rally-fades-in-range_1d
idea: 132-01_sharp-rally-fades-in-range
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (56 of 56; 90 % needed).
Evidence:
- Main measure: mean short-signed unusual 3-bar move (return minus normal 3-bar drift) after each case: 0.0115596; t of the mean, cases of one day summed: 1.04032 (threshold: confirm t >= 2 with Spearman > 0; reject t <= -2; fewer than 30 cases inconclusive)
- Supporting check: Spearman(rally_fade last_history_value, short-signed unusual 3-bar move) > 0: -0.111111, passed: False
- Counts: cases: 54, days: 48
- Decided by: The t of the mean short-signed unusual move lies between -2 and 2.
- Reading: Cases are the forecast's short bets (rise of at least 2 forecast points from its lowest short level since the last bet), first per 3-bar grid cell of each window, kept only on bars the record marks choppy and agitated, with the 3-bar return inside the window; the day-clustered t uses deviations summed per UTC day with a G/(G-1) correction; the plan's 'fewer than 30 cases' is applied as the minimum count (not observable).
- Size: unusual move +1.16 % (t 1.05, the cases of one day together: 48 days) per case over 3 bars, 0.128 of the coin's usual move (8.81 %); normal drift in its direction -0.51 %, total +0.65 %; 54 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.040 (not below 1), 54 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/132-01_sharp-rally-fades-in-range_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/132-01_sharp-rally-fades-in-range_1d`
Measure: `measure.py`
