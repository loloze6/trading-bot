---
plan: 114-02_young-fall-bounce-given-back_1d
idea: 114-02_young-fall-bounce-given-back
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (4542 of 4542; 90 % needed).
Evidence:
- Main measure: mean short score (-forecast/10) x -(10-bar return - coin mean 10-bar return), falling regime, forecast < 0, non-overlapping grid: -0.00209369; t of the mean (cases of one day summed): -0.10661 (threshold: mean > 0 with t >= 2 (confirm, with younger half > older half); mean < 0 with t <= -2 (reject); at least 30 cases on 30 distinct days)
- Supporting check: younger-half mean score minus older-half mean score: 0.0112499, passed: True
- Counts: cases: 444, distinct days: 144
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.107 (below 1), 444 cases (30 needed).
- Reading: Score t uses the mean of case scores with a standard error from per-day summed deviations; days since the falling state began are ranked by 5-day close rise / recorded raw value (= scale x (1 + n - 20)), cases with no 5-day rise inside the window are left out of the halves, and the halves are the floor(N/2) youngest vs the floor(N/2) oldest.
- Size: unusual move +0.04 % (t 0.05, the cases of one day together: 420 days) per case over 10 bars, 0.001 of the coin's usual move (14.97 %); normal drift in its direction -0.96 %, total -0.92 %; 779 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.107 (below 1), 444 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-02_young-fall-bounce-given-back_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-02_young-fall-bounce-given-back_1d`
Measure: `measure.py`
