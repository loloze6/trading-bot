---
plan: 133-01.c1.g2.b1_volume-breakout-more-coins_4h
idea: 133-01.c1.g2.b1_volume-breakout-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 3-bar excess return of breakout bars over the coin's mean 3-bar return: 0.0018415; t of the mean, deviations summed per day: 1.9929 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: heavier-minus-lighter half (median forecast) mean excess return: 0.00552364, passed: True
- Counts: cases: 7036, independent cases (days): 2184, heavier half cases: 3518, lighter half cases: 3518
- Decided by: Inconclusive: the main t lies between -2 and 2 (or its sign does not match), and no reject rule is met. (Welch t of the difference: 4.147)
- Reading: Independent cases are counted as the distinct UTC days the cases fall on (cases on the same day summed into one piece of evidence); the main t uses deviations summed per day; the heavier half is forecast above the median, the lighter half forecast at or below it; the coin's mean 3-bar return is over its non-overlapping grid of all windows; the plan's 'else inconclusive' minimum is applied as 'not observable'.
- Size: unusual move +0.13 % (t 1.86, the cases of one day together: 2892 days) per case over 3 bars, 0.030 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.21 %; 13546 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.993 (not below 1), 2184 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1_volume-breakout-more-coins_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1.g2.b1_volume-breakout-more-coins_4h`
Measure: `measure.py`
