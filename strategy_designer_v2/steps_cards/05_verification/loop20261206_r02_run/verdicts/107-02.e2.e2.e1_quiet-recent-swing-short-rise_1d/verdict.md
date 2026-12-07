---
plan: 107-02.e2.e2.e1_quiet-recent-swing-short-rise_1d
idea: 107-02.e2.e2.e1_quiet-recent-swing-short-rise
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2373 of 2373; 90 % needed).
Evidence:
- Main measure: pooled slope of demeaned 10-day forward return on forecast, regime grid: 0.000631636; OLS slope t: 0.35867 (threshold: confirm: slope > 0 with t >= 2 (and supporting check > 0); reject: slope < 0 with t <= -2)
- Supporting check: book minus holding, mean daily return on regime days, before costs: -0.000838245, passed: False
- Counts: grid cases in the regime: 264, cases with a forecast above 0: 222, regime days of the book: 1228
- Decided by: The t is between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.359 (below 1), 222 cases (30 needed).
- Reading: Situation = recorded raw centred ratio below 0 with a positive forecast (a bar with no recorded raw value counts as not agreeing); coin mean 10-day return = mean of that coin's non-overlapping grid returns over all its windows; slope t = pooled OLS with intercept of demeaned grid return on forecast over regime grid cases; supporting check = mean over regime days of (mean over in-regime coins of allocation x next-close return) minus (mean of the same coins' next-close returns), before costs.
- Size: unusual move -1.21 % (t -1.03, the cases of one day together: 153 days) per case over 10 bars, -0.069 of the coin's usual move (17.27 %); normal drift in its direction +1.56 %, total +0.35 %; 196 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.359 (below 1), 222 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-02.e2.e2.e1_quiet-recent-swing-short-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-02.e2.e2.e1_quiet-recent-swing-short-rise_1d`
Measure: `measure.py`
