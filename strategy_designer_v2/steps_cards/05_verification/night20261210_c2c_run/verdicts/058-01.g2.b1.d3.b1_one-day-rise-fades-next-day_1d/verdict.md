---
plan: 058-01.g2.b1.d3.b1_one-day-rise-fades-next-day_1d
idea: 058-01.g2.b1.d3.b1_one-day-rise-fades-next-day
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1298 of 1298; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-direction next-bar return minus coin mean daily return: 0.000453703; t of the weighted mean, cases of a day summed into one: 0.189848 (threshold: weighted mean short-direction excess next-bar return > 0 with t >= 2 (confirm), < 0 with t <= -2 (reject), plus Spearman rho > 0 for confirm; at least 100 distinct case-days)
- Supporting check: Spearman rho between |forecast| and short-direction excess next-bar return over cases: 0.0341097, passed: True
- Counts: distinct case-days: 541, cases: 1292
- Decided by: t is between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.190 (below 1), 541 cases (30 needed).
- Reading: Cases are bars with regime_trend 'falling', regime_agitation 'agitated' and forecast < 0 whose next close is in the same window; the weighted mean is sum(|f|*x)/sum(|f|) over all cases and its t uses a day-clustered standard error (each day's weighted deviations summed into one), while the Spearman correlation is taken over individual cases.
- Size: unusual move +0.01 % (t 0.04, the cases of one day together: 409 days) per case over 1 bars, 0.001 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.10 %; 860 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.190 (below 1), 541 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/058-01.g2.b1.d3.b1_one-day-rise-fades-next-day_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/058-01.g2.b1.d3.b1_one-day-rise-fades-next-day_1d`
Measure: `measure.py`
