---
plan: 105-01_fresh-low-agitated-rebound_1d
idea: 105-01_fresh-low-agitated-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2420 of 2420; 90 % needed).
Evidence:
- Main measure: slope t of excess 5-bar return on forecast (day-pooled): 0.00165065; day-clustered OLS slope t: 1.53733 (threshold: t >= 2 (with top-minus-bottom third > 0) confirms; t <= -2 rejects)
- Supporting check: top-third minus bottom-third mean excess 5-bar return: 0.0185426, passed: True
- Counts: grid cases: 465, distinct days: 198
- Decided by: The slope t is between -2 and 2.
- Reading: Situation = a recorded (or price-recomputed) 30-day-low freshness value between 1 and 30 with a long forecast; the slope t pools one day's cases by clustering the OLS standard error on the UTC day (per-day sums of score terms, G/(G-1) correction); regime cases are bars with regime_trend 'falling' and regime_agitation 'agitated'; thirds are split by forecast rank with ties broken by record order; the plan's minimum counts, when not reached, give 'not observable'.
- Size: unusual move -0.18 % (t -0.21, the cases of one day together: 126 days) per case over 5 bars, 0.002 of the coin's usual move (11.13 %); normal drift in its direction +0.45 %, total +0.27 %; 170 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.537 (not below 1), 465 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r09_run/plans/105-01_fresh-low-agitated-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/105-01_fresh-low-agitated-rebound_1d`
Measure: `measure.py`
