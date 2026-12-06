---
plan: 072-03.b1.g1_choppy-calm-deep-bounce-fades_1d
idea: 072-03.b1.g1_choppy-calm-deep-bounce-fades
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1307 of 1307; 90 % needed).
Evidence:
- Main measure: slope of short-direction excess 10-bar return on |forecast| (day-clustered t): 0.00256016; day-clustered OLS slope t: 1.51809 (threshold: confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2; fewer than 30 independent days: not observable)
- Supporting check: mean short-direction excess 10-bar return over cases > 0: 0.00714461, passed: True
- Counts: cases: 290, cases (independent days): 211
- Decided by: The slope's t is between -2 and 2.
- Reading: Situation = close above the prior close in the same window and raw depth below 0 on bars with forecast < 0 (first bar of a window and bars with no raw value left out); a case is the first short bet (rise of the short forecast by >= 2 points from its lowest level since the last bet, reset at flat) in each 10-bar grid cell from each window's first row, all coins in the record used; holding = mean of non-overlapping 10-bar returns on the same grid over all the coin's windows; the slope's t uses a day-clustered (CR1) standard error, and the 30 minimum is read on the number of distinct case days.
- Size: unusual move +0.71 % (t 0.65, the cases of one day together: 211 days) per case over 10 bars, 0.054 of the coin's usual move (14.55 %); normal drift in its direction -0.55 %, total +0.16 %; 290 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.518 (not below 1), 211 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/072-03.b1.g1_choppy-calm-deep-bounce-fades_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/072-03.b1.g1_choppy-calm-deep-bounce-fades_1d`
Measure: `measure.py`
