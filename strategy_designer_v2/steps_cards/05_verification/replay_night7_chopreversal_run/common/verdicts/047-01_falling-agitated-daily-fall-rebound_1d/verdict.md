---
plan: 047-01_falling-agitated-daily-fall-rebound_1d
idea: 047-01_falling-agitated-daily-fall-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2109 of 2109; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast, bars with forecast > 0: 0.000211399; slope t, SE clustered by day: 0.709331 (threshold: confirm: day-clustered slope t >= 2 and forecast-weighted mean excess return > 0; reject: t <= -2; otherwise inconclusive; at least 100 cases on at least 50 distinct days)
- Supporting check: forecast-weighted mean next-day excess return > 0: 0.00302988, passed: True
- Counts: down-day cases: 2080, distinct days: 727
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.709 (below 1), 2080 cases (30 needed).
- Reading: The situation is a bar whose raw one-day return (day_fall last_history_value, price return where not recorded) is below 0 with forecast > 0; cases are bars with forecast > 0 and a next close in the same window, pooled over all coins, the coin's mean daily return taken over all its in-window daily returns, and the slope's day-clustered SE uses the CR1 small-sample factor G/(G-1)*(N-1)/(N-K).
- Size: unusual move +0.15 % (t 0.58, the cases of one day together: 524 days) per case over 1 bars, 0.031 of the coin's usual move (4.82 %); normal drift in its direction +0.08 %, total +0.22 %; 1332 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.709 (below 1), 2080 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_chopreversal_run/plans/047-01_falling-agitated-daily-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_chopreversal_run/common/backtests/047-01_falling-agitated-daily-fall-rebound_1d`
Measure: `measure.py`
