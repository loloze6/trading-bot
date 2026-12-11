---
plan: 127-03_early-rise-volume-spell-continues_1d
idea: 127-03_early-rise-volume-spell-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (4155 of 4155; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-bar return on forecast (grid bars, forecast > 0): -0.00380631; OLS slope t: -2.10599 (threshold: t >= 2 confirms (with the supporting check), t <= -2 rejects, otherwise inconclusive)
- Supporting check: mean excess 5-bar return on grid bars with forecast > 0 above 0: 0.0171751, passed: True
- Counts: grid cases with a forecast above 0: 796
- Decided by: The slope's t is -2 or less. No effect (common/verdicts.md): the plan's reject rule is met.
- Reading: The coin's mean 5-bar return is the mean of all its non-overlapping grid returns (positions 0,5,10,... of each window) over all windows; the slope is an OLS fit with intercept of excess return on forecast, pooled over coins; the situation is the log volume ratio above 0 on the long side; the plan's minimum of 100 cases, if unmet, gives 'not observable'.
- Size: unusual move +1.58 % (t 2.28, the cases of one day together: 604 days) per case over 5 bars, 0.109 of the coin's usual move (11.99 %); normal drift in its direction +0.85 %, total +2.43 %; 868 cases
- Effect check (common/verdicts.md): no effect: the plan's reject rule is met
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/127-03_early-rise-volume-spell-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/127-03_early-rise-volume-spell-continues_1d`
Measure: `measure.py`
