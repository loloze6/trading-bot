---
plan: 133-03_small-trade-burst-move-reverts_1d
idea: 133-03_small-trade-burst-move-reverts
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean directed 2-bar excess return of cases: 0.00319301; t of the mean, cases of one day summed: 1.5467 (threshold: confirm: mean > 0 with t >= 2 and corr > 0; reject: mean < 0 with t <= -2; else inconclusive)
- Supporting check: corr(|forecast|, directed excess return) > 0: -0.0118281, passed: False
- Counts: cases: 3130, distinct days: 1607
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation = raw component non-zero with the forecast against the close-to-close day's move (windows' first bars left out); cases = the first bet in each 2-bar grid cell from each window's first row, the coin's mean 2-bar return from that grid pooled over its windows; t uses a standard error from per-day sums of deviations; the plan's 'inconclusive with too few cases' is reported as 'not observable'.
- Size: unusual move +0.32 % (t 1.55, the cases of one day together: 1607 days) per case over 2 bars, 0.037 of the coin's usual move (7.74 %); normal drift in its direction -0.02 %, total +0.30 %; 3130 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.547 (not below 1), 3130 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-03_small-trade-burst-move-reverts_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-03_small-trade-burst-move-reverts_1d`
Measure: `measure.py`
