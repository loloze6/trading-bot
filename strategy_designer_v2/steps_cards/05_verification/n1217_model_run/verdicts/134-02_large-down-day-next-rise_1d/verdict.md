---
plan: 134-02_large-down-day-next-rise_1d
idea: 134-02_large-down-day-next-rise
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of position x (next-day return - coin mean daily return) on forecast > 0 bars: 0.000552124; t, cases of one day summed: 1.04988 (threshold: confirm t >= 2 with positive top-minus-bottom difference; reject t <= -2)
- Supporting check: top-minus-bottom third mean next-day excess return (Welch t 3.731): 0.00483369, passed: True
- Counts: down-day cases: 15345, days: 3056, top third cases: 5115, bottom third cases: 5115
- Decided by: Inconclusive: the main-measure t lies between -2 and 2.
- Reading: Situation bars are those whose raw fall_depth value (one-day vol-scaled return) is below 0 with a positive forecast; cases are bars with forecast > 0 and a next close in the same window; the main t uses a day-clustered standard error (per-day sums of deviations, with D/(D-1) correction); thirds are cut at the 1/3 and 2/3 quantiles of the pooled cases' forecasts; the supporting check compares unweighted excess returns; the 300-case minimum gives 'not observable' when not reached.
- Size: unusual move +0.05 % (t 0.40, the cases of one day together: 2109 days) per case over 1 bars, 0.008 of the coin's usual move (5.47 %); normal drift in its direction +0.17 %, total +0.22 %; 8305 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.050 (not below 1), 5115 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/134-02_large-down-day-next-rise_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/134-02_large-down-day-next-rise_1d`
Measure: `measure.py`
