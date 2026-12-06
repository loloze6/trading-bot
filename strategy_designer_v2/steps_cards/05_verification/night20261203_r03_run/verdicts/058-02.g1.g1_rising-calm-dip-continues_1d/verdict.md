---
plan: 058-02.g1.g1_rising-calm-dip-continues_1d
idea: 058-02.g1.g1_rising-calm-dip-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2130 of 2130; 90 % needed).
Evidence:
- Main measure: mean short gain vs holding: (-forecast/10) x -(5-bar return - coin mean 5-bar return): -0.000358026; t of the mean, cases of one day summed: -0.0463552 (threshold: mean gain > 0 with t >= 2 (confirm, with the deeper half lower); mean gain < 0 with t <= -2 (reject))
- Supporting check: deeper-half minus shallower-half mean excess 5-bar return (must be < 0): -0.0139318, passed: True
- Counts: independent cases (days): 206, cases (coin-bars): 397
- Decided by: The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.046 (below 1), 206 cases (30 needed).
- Reading: Cases are the grid bars (positions 0,5,10,... of each window, with t+5 inside the window) in rising calm with forecast < 0, the coin mean is its mean non-overlapping 5-bar return over all its windows, the reported mean is over cases with a t whose deviations are summed per UTC day (the workflow's 'how sure' t), the deeper half is forecast <= the median and the shallower half forecast > it (supporting value = deeper minus shallower mean excess return), and fewer than 30 days is reported as 'not observable'.
- Size: unusual move -0.13 % (t -0.24, the cases of one day together: 362 days) per case over 5 bars, 0.004 of the coin's usual move (11.09 %); normal drift in its direction -0.73 %, total -0.86 %; 543 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.046 (below 1), 206 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/058-02.g1.g1_rising-calm-dip-continues_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/058-02.g1.g1_rising-calm-dip-continues_1d`
Measure: `measure.py`
