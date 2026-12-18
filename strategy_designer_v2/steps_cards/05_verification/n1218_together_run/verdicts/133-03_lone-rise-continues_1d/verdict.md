---
plan: 133-03_lone-rise-continues_1d
idea: 133-03_lone-rise-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 5-bar return on cases: -0.00403347; t of the mean, cases of a day summed into one: -0.500371 (threshold: confirm: mean excess > 0 with t >= 2 and upper half beats lower half; reject: mean excess < 0 with t <= -2; else inconclusive; needs >= 100 cases on >= 60 days)
- Supporting check: upper-half minus lower-half mean excess return: 0.0148958, passed: True
- Counts: cases: 617, distinct days: 213
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.500 (below 1), 617 cases (30 needed).
- Reading: Situation raw values are the recorded rise/lone last_history_value (recomputed from closes only where missing); cases are grid bars (positions 0,5,10,... per window) with forecast > 0 and a close 5 bars later in the same window; the coin's drift is the mean 5-bar return over all grid bars of all its windows; the t sums each UTC day's deviations into one (clustered standard error with D/(D-1) correction); the upper half is forecast strictly above the median, the lower half at or below it; too few cases gives 'not observable' as the workflow requires.
- Size: unusual move -0.46 % (t -1.19, the cases of one day together: 817 days) per case over 5 bars, -0.038 of the coin's usual move (12.20 %); normal drift in its direction +0.73 %, total +0.26 %; 1717 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.500 (below 1), 617 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-03_lone-rise-continues_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-03_lone-rise-continues_1d`
Measure: `measure.py`
