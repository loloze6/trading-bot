---
plan: 122-02.e1_rising-market-swing-scaled-continuation_1d
idea: 122-02.e1_rising-market-swing-scaled-continuation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (5507 of 5507; 90 % needed).
Evidence:
- Main measure: slope of next-5-bar excess return on the recorded forecast (grid cases, forecast > 0), before costs: 0.00111135; slope t, day-clustered: 0.926655 (threshold: confirm: t >= 2 with top-third mean excess > 0; reject: t <= -2; inconclusive otherwise or with fewer than 30 independent days)
- Supporting check: top-third mean excess 5-bar return above 0: 0.0225169, passed: True
- Counts: independent days of cases: 400, cases: 1097, top-third cases: 366
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.927 (below 1), 366 cases (30 needed).
- Reading: The situation is the recorded raw swing-scaled 5-day rise above 0 (recomputed from prices only where not recorded) on long bars; the slope is ordinary least squares over the cases with a standard error clustered by day (each day's score contributions summed into one piece of evidence), the top third is the cases with a forecast at or above the 2/3 quantile of the cases' forecasts, and 'fewer than 30 independent days' is treated as the plan's minimum count, giving 'not observable'.
- Size: unusual move +0.63 % (t 0.96, the cases of one day together: 763 days) per case over 5 bars, 0.039 of the coin's usual move (11.99 %); normal drift in its direction +0.85 %, total +1.49 %; 1319 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.927 (below 1), 366 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/122-02.e1_rising-market-swing-scaled-continuation_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/122-02.e1_rising-market-swing-scaled-continuation_1d`
Measure: `measure.py`
