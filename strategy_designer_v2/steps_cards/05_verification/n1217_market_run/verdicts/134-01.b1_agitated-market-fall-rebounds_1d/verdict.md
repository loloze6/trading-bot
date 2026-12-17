---
plan: 134-01.b1_agitated-market-fall-rebounds_1d
idea: 134-01.b1_agitated-market-fall-rebounds
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (3845 of 3845; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return (close[t+1]/close[t]-1 minus coin mean daily return), forecast > 0: 0.00214537; t of the weighted mean, cases summed per day: 0.751302 (threshold: confirm: > 0 with t >= 2 (by day) and top-minus-bottom-third > 0; reject: < 0 with t <= -2 (by day))
- Supporting check: mean excess return, top third by forecast minus bottom third: 0.00310321, passed: True
- Counts: distinct days with forecast > 0: 1030, cases: 3788
- Decided by: The t by day lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.751 (below 1), 3788 cases (30 needed).
- Reading: The situation check counts an active bar as agreeing when the raw market move (last_history_value, else market_return) is below 0 and the forecast is positive; the t clusters forecast-weighted deviations from the weighted mean summed per UTC day; the thirds are the n//3 cases with the highest and lowest forecast, compared by their plain mean excess return; the plan's 'fewer than 100 distinct days' is applied as the minimum count giving 'not observable'.
- Size: unusual move +0.16 % (t 0.65, the cases of one day together: 692 days) per case over 1 bars, 0.029 of the coin's usual move (5.20 %); normal drift in its direction +0.09 %, total +0.25 %; 2499 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.751 (below 1), 3788 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/134-01.b1_agitated-market-fall-rebounds_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/134-01.b1_agitated-market-fall-rebounds_1d`
Measure: `measure.py`
