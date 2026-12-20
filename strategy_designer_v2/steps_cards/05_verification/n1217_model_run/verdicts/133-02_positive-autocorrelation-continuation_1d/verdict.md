---
plan: 133-02_positive-autocorrelation-continuation_1d
idea: 133-02_positive-autocorrelation-continuation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: |forecast|-weighted mean of forecast-signed next-day excess return: -0.0026085; day-clustered t of the weighted mean: -1.70967 (threshold: confirm: weighted mean > 0 with t >= 2 and top-minus-bottom > 0; reject: weighted mean < 0 with t <= -2)
- Supporting check: top-third minus bottom-third mean signed excess by |forecast|: -0.00376506, passed: False
- Counts: in-regime cases: 10600, distinct days: 2849
- Decided by: The t lies between -2 and 2, meeting neither the confirm nor the reject rule. No effect (common/verdicts.md): t in the idea's direction -1.710 (below 1), 10600 cases (30 needed).
- Reading: In-regime means the detector's 'trending' regime column; the expected side is the sign of today's return centred on its 60-day mean (raw ac_cont sign where in-window history is short, where the regime column also stands for the autocorrelation rule); the coin's mean is the mean of all its in-window next-day returns; the t is the weighted mean over a day-clustered standard error (weighted deviations summed per UTC day); thirds are the lowest and highest n//3 cases by |forecast| pooled over coins, compared by unweighted mean; the plan's minimum counts, when not reached, give 'not observable'.
- Size: unusual move -0.11 % (t -0.81, the cases of one day together: 2178 days) per case over 1 bars, -0.017 of the coin's usual move (5.34 %); normal drift in its direction -0.00 %, total -0.12 %; 5825 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.710 (below 1), 10600 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/133-02_positive-autocorrelation-continuation_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-02_positive-autocorrelation-continuation_1d`
Measure: `measure.py`
