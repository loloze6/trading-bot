---
plan: 092-03_light-volume-range-low-fall_1d
idea: 092-03_light-volume-range-low-fall
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 5-bar unusual move (return minus coin drift) in the short direction over short bets: 0.00747416; t of the mean, cases of one day taken together: 1.1763 (threshold: confirm: mean > 0 with day-clustered t >= 2 over >= 30 cases and Spearman > 0; reject: mean < 0 with t <= -2 over >= 30 cases)
- Supporting check: Spearman of forecast vs 5-bar return minus drift on grid bars in the situation: 0.176741, passed: True
- Counts: cases: 426, days of cases: 300, supporting grid bars in situation: 240
- Decided by: Inconclusive rule: t between -2 and 2 (or undefined) with at least 30 cases.
- Reading: Situation recomputed from closes per window (close within 2 % of the 30-close low incl. bar t, 30-bar return in percent within +/-10 %), falling back on the recorded regime where a window lacks 30 bars of history; a case is the first bet (forecast fall of >= 2 points from its least-negative level since the last bet, reset at flat) in each 5-bar grid cell from each window's first row, with drift the coin's mean non-overlapping 5-bar return over all its windows, t clustered by signal day without small-sample correction, and the supporting check uses grid bars where that same situation holds.
- Size: unusual move +0.75 % (t 1.18, the cases of one day together: 300 days) per case over 5 bars, 0.038 of the coin's usual move (12.57 %); normal drift in its direction -0.68 %, total +0.07 %; 426 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.176 (not below 1), 300 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_lowrebound_run/plans/092-03_light-volume-range-low-fall_1d.md`
Record: `steps_cards/04_backtest/night11_lowrebound_run/backtests/092-03_light-volume-range-low-fall_1d`
Measure: `measure.py`
