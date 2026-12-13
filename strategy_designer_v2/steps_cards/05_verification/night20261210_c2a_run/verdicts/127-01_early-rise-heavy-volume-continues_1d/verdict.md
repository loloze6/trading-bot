---
plan: 127-01_early-rise-heavy-volume-continues_1d
idea: 127-01_early-rise-heavy-volume-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (3704 of 3704; 90 % needed).
Evidence:
- Main measure: mean 5-bar excess return over the coin's mean 5-bar return, cells with forecast > 0: 0.0199855; t of the mean, cases of one day together: 1.81586 (threshold: confirm: mean > 0 with day-clustered t >= 2.0 and check passes; reject: mean < 0 with t <= -2.0)
- Supporting check: mean excess, forecast >= median minus below median: -0.0232778, passed: False
- Counts: independent cases (grid cells in the situation): 719, days the cases fall on: 336
- Decided by: The t lies between -2.0 and 2.0 (inconclusive rule).
- Reading: Situation = raw volume ratio > 1 with a positive forecast (regime excluded from the check); coin's mean 5-bar return taken on the same non-overlapping grid over all its windows; t clusters cases by UTC day with a G/(G-1) correction; the median split puts cases equal to the median in the high group, and an empty low group counts as a failed check.
- Size: unusual move +0.97 % (t 1.69, the cases of one day together: 865 days) per case over 5 bars, 0.061 of the coin's usual move (11.99 %); normal drift in its direction +0.84 %, total +1.80 %; 1387 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.816 (not below 1), 336 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/127-01_early-rise-heavy-volume-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/127-01_early-rise-heavy-volume-continues_1d`
Measure: `measure.py`
