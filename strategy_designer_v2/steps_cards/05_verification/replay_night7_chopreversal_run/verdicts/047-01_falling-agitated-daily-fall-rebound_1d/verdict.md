---
plan: 047-01_falling-agitated-daily-fall-rebound_1d
idea: 047-01_falling-agitated-daily-fall-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (788 of 788; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast, bars with forecast > 0: 0.000451296; slope t, SE clustered by day: 1.38713 (threshold: confirm: day-clustered slope t >= 2 and forecast-weighted mean excess return > 0; reject: t <= -2; otherwise inconclusive; at least 100 cases on at least 50 distinct days)
- Supporting check: forecast-weighted mean next-day excess return > 0: 0.00696842, passed: True
- Counts: down-day cases: 778, distinct days: 471
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule).
- Reading: The situation is a bar whose raw one-day return (day_fall last_history_value, price return where not recorded) is below 0 with forecast > 0; cases are bars with forecast > 0 and a next close in the same window, pooled over all coins, the coin's mean daily return taken over all its in-window daily returns, and the slope's day-clustered SE uses the CR1 small-sample factor G/(G-1)*(N-1)/(N-K).
- Size: unusual move +0.47 % (t 1.75, the cases of one day together: 318 days) per case over 1 bars, 0.106 of the coin's usual move (4.73 %); normal drift in its direction +0.12 %, total +0.59 %; 493 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.387 (not below 1), 778 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_chopreversal_run/plans/047-01_falling-agitated-daily-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_chopreversal_run/backtests/047-01_falling-agitated-daily-fall-rebound_1d`
Measure: `measure.py`
