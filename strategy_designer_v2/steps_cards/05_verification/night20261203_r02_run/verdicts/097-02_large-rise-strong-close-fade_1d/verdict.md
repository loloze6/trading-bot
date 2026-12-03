---
plan: 097-02_large-rise-strong-close-fade_1d
idea: 097-02_large-rise-strong-close-fade
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (699 of 699; 90 % needed).
Evidence:
- Main measure: mean unusual move (2-bar return minus normal drift, short side) on short signals: -0.00169252; t of the mean, cases of one day summed: -0.462473 (threshold: confirm: mean unusual move > 0 with day-clustered t >= 2 and supporting check passing; reject: mean < 0 with t <= -2)
- Supporting check: Welch t, unusual move of cases above minus below median |forecast|: None, passed: False
- Counts: distinct case days: 361, cases: 541, cases above median: 0, cases below median: 233
- Decided by: t between -2 and 2 (inconclusive rule).
- Reading: A case is the first short bet (short forecast rising >= 2 points from its low since the last bet) in each 2-bar grid cell from each window's first row, its forecast size is |forecast| at that bar, cases equal to the median are in neither group, and the day-clustered t uses the G/(G-1) correction.
- Size: unusual move -0.17 % (t -0.46, the cases of one day together: 361 days) per case over 2 bars, -0.022 of the coin's usual move (6.62 %); normal drift in its direction -0.13 %, total -0.30 %; 541 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction -0.462 (below 1), 0 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/097-02_large-rise-strong-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/097-02_large-rise-strong-close-fade_1d`
Measure: `measure.py`
