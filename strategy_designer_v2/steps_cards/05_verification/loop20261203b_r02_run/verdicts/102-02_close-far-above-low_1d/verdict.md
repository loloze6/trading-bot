---
plan: 102-02_close-far-above-low_1d
idea: 102-02_close-far-above-low
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1056 of 1056; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar return of signal cases over the coin's mean 3-bar return (before costs): -0.000718036; t of the mean, deviations summed per day: -0.161478 (threshold: confirm: mean > 0 with t >= 2 on >= 30 independent days and positive slope; reject: mean < 0 with t <= -2 on >= 30 independent days)
- Supporting check: OLS slope of cases' excess 3-bar return on forecast at signal bar: 0.000664164, passed: True
- Counts: independent days of cases: 435, cases: 671
- Decided by: t between -2 and 2 on at least 30 independent days, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.161 (below 1), 435 cases (30 needed).
- Reading: A signal is a rise of the positive forecast of at least 2 points from its lowest level since the last bet (reset to 0 when flat), the first per 3-bar grid cell of each window counted from its first row, with signals lacking 3 bars ahead in the window dropped; the t uses the per-case mean with a day-clustered standard error (deviations summed per day, G/(G-1) correction) and the slope is ordinary least squares over the cases.
- Size: unusual move -0.07 % (t -0.16, the cases of one day together: 435 days) per case over 3 bars, -0.011 of the coin's usual move (8.36 %); normal drift in its direction +0.32 %, total +0.25 %; 671 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.161 (below 1), 435 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/102-02_close-far-above-low_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/102-02_close-far-above-low_1d`
Measure: `measure.py`
