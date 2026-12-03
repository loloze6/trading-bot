---
plan: 064-01.g2.c1.c1.c2.c1_deep-dip-falls-further-shortly_1d
idea: 064-01.g2.c1.c1.c2.c1_deep-dip-falls-further-shortly
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1751 of 1751; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean drift-removed 3-bar return in the short's direction: 0.000472028; t of weighted mean, cases of one day summed: 0.0587089 (threshold: confirm: mean > 0 with t >= 2 and correlation > 0; reject: mean < 0 with t <= -2)
- Supporting check: correlation of forecast with drift-removed 3-bar return: -0.123084, passed: False
- Counts: cases: 572, distinct days: 299
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.059 (below 1), 572 cases (30 needed).
- Reading: Cases are grid bars (positions 0,3,6,... of each window) with forecast < 0 and regime_trend 'rising' and regime_agitation 'agitated' and a close 3 bars later in the window; drift is the coin's mean non-overlapping 3-bar return over all its windows; the t is the weighted mean over a day-clustered standard error (weighted deviations summed per UTC day, G/(G-1) correction); the correlation is unweighted Pearson between forecast and drift-removed return; the plan's 'at least 30 cases on distinct days' is read as at least 30 distinct days.
- Size: unusual move +0.88 % (t 1.42, the cases of one day together: 309 days) per case over 3 bars, 0.095 of the coin's usual move (8.36 %); normal drift in its direction -0.44 %, total +0.44 %; 474 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.059 (below 1), 572 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c1.c2.c1_deep-dip-falls-further-shortly_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c1.c1.c2.c1_deep-dip-falls-further-shortly_1d`
Measure: `measure.py`
