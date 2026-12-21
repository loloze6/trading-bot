---
plan: 133-03.g1_choppy-market-fall-rebounds_1d
idea: 133-03.g1_choppy-market-fall-rebounds
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (3408 of 3408; 90 % needed).
Evidence:
- Main measure: mean of position x (next-day return - coin's mean daily return) on long bars: 0.00183972; t of the mean, cases of one day summed together: 1.69346 (threshold: confirm: positive with t >= 2 and supporting check passes; reject: negative with t <= -2)
- Supporting check: upper minus lower half (median of post_pipeline_value) mean next-day excess return: 0.00680085, passed: True
- Counts: coin-days with a position: 3184, distinct days: 1574
- Decided by: The t of the main measure lies between -2 and +2.
- Reading: Bars with a position are bars with postRebalance_current_allocation > 0 and a next close in the same window, whatever their regime; the t clusters deviations by UTC day; the upper half is post_pipeline_value strictly above the median and the lower half at or below it; the coin's mean daily return is over every bar of all its windows.
- Size: unusual move +0.08 % (t 0.43, the cases of one day together: 1241 days) per case over 1 bars, 0.022 of the coin's usual move (5.34 %); normal drift in its direction +0.16 %, total +0.24 %; 2298 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.693 (not below 1), 1574 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/133-03.g1_choppy-market-fall-rebounds_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-03.g1_choppy-market-fall-rebounds_1d`
Measure: `measure.py`
