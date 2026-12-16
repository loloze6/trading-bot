---
plan: 133-01.e2.e1.e1_young-calm-uptrend-continues_1d
idea: 133-01.e2.e1.e1_young-calm-uptrend-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1641 of 1641; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of excess 10-day return on forecast (forecast > 0 grid cells): 0.000156921; OLS slope t: 0.047349 (threshold: confirm: slope > 0 with t >= 2 and supporting difference > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean excess 10-day return, youth >= 0.4 minus youth < 0.4 (Welch t); Welch t = 1.552: 0.0410987, passed: True
- Counts: independent grid cells with forecast above 0: 158, younger group cells (youth >= 0.4): 59, older group cells (youth < 0.4): 99
- Decided by: Inconclusive rule: the slope's |t| is below 2. No effect (common/verdicts.md): t in the idea's direction +0.047 (below 1), 59 cases (30 needed).
- Reading: Situation bars are those whose recorded youth reading (last_history_value) is above 0, on the long side; cells are bars at positions 0, 10, 20, ... of each window with a full 10 bars ahead in the window; the holding mean is the coin's mean 10-day return over all such cells of all its windows; the younger group is youth >= 0.4 (age up to 35 days past entry, weeks 2 to 5) and the older youth < 0.4; with no active bar the situation check passes vacuously.
- Size: unusual move +2.61 % (t 0.63, the cases of one day together: 34 days) per case over 10 bars, 0.171 of the coin's usual move (14.91 %); normal drift in its direction +1.46 %, total +4.07 %; 47 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.047 (below 1), 59 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-01.e2.e1.e1_young-calm-uptrend-continues_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-01.e2.e1.e1_young-calm-uptrend-continues_1d`
Measure: `measure.py`
