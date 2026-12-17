---
plan: 133-03.b1.b2_broken-tested-low-ten-days_1d
idea: 133-03.b1.b2_broken-tested-low-ten-days
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 10-bar excess fall (drift removed, sign flipped) after short bets: 0.0154789; t of the mean, cases of one day taken together: 2.23009 (threshold: confirm: t >= +2 with positive slope; reject: t <= -2; at least 30 cases over 30 distinct days)
- Supporting check: OLS slope of excess fall on touch count: -0.00823871, passed: False
- Counts: independent cases: 690, distinct days: 511
- Decided by: Main-measure t >= +2 but the slope on the touch count is not positive: the inconclusive rule.
- Reading: A case is the first short bet (forecast rise of >= 2 points on the short side) in each 10-bar grid cell counted from each window's first row, its 10-bar return taken from that bet's close inside the window, the drift is the coin's mean of non-overlapping 10-bar grid returns pooled over all its windows, the t uses deviations summed per UTC day with a G/(G-1) correction, the slope is ordinary least squares on the recorded touch count at the signal bar, and the plan's 'fewer than 30 cases or 30 days' is reported as not observable.
- Size: unusual move +1.55 % (t 2.23, the cases of one day together: 511 days) per case over 10 bars, 0.087 of the coin's usual move (16.73 %); normal drift in its direction -1.01 %, total +0.54 %; 690 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.230 (not below 1), 690 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-03.b1.b2_broken-tested-low-ten-days_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b1.b2_broken-tested-low-ten-days_1d`
Measure: `measure.py`
