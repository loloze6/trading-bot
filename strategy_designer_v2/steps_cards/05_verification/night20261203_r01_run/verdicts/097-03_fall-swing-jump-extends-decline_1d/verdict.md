---
plan: 097-03_fall-swing-jump-extends-decline_1d
idea: 097-03_fall-swing-jump-extends-decline
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (691 of 691; 90 % needed).
Evidence:
- Main measure: mean short-direction 10-day excess return: 0.031279; t of the mean, cases of one day summed: 1.38413 (threshold: confirm: t >= 2 over at least 30 cases with the check above 0; reject: t <= -2 over at least 30 cases)
- Supporting check: upper minus lower half of |forecast|, mean short-direction excess return: -0.00909423, passed: False
- Counts: cases: 63, days: 41
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: The 3-day return is close[t]/close[t-3]-1 inside the window, so the first 3 rows of each window are left out of the situation check; the coin's mean 10-day return is the mean over all its windows' non-overlapping grid returns; the t sums deviations per UTC day with a D/(D-1) correction; the upper half is |forecast| above the median and the lower half at or below it; fewer than 30 cases is reported as not observable.
- Size: unusual move +2.18 % (t 1.75, the cases of one day together: 178 days) per case over 10 bars, 0.118 of the coin's usual move (15.04 %); normal drift in its direction -1.45 %, total +0.72 %; 227 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.384 (not below 1), 63 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/097-03_fall-swing-jump-extends-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/097-03_fall-swing-jump-extends-decline_1d`
Measure: `measure.py`
