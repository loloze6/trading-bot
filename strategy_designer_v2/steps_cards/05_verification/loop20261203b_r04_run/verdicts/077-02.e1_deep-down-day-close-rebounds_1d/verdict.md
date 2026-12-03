---
plan: 077-02.e1_deep-down-day-close-rebounds_1d
idea: 077-02.e1_deep-down-day-close-rebounds
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on the forecast (forecast > 0 bars): 0.000720809; t (day-clustered): 1.78228 (threshold: confirm: slope > 0 with t >= 2 and supporting mean > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean of position x next-day excess return on the same bars: 0.000976254, passed: True
- Counts: cases: 1187, days: 576
- Decided by: The slope's |t| is below 2.
- Reading: The situation is a down close (close below the previous close in the same window, first rows of windows left out of the check) with a recorded depth value at or below 0 and a positive forecast; cases are all bars with forecast > 0 and a next close in the same window; the slope is OLS with an intercept, its t from day-clustered standard errors (CR1 small-sample factor); the minimum of 100 cases over 50 days is read as cases with forecast > 0 and distinct UTC dates.
- Size: unusual move +0.12 % (t 0.51, the cases of one day together: 446 days) per case over 1 bars, 0.023 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.22 %; 806 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.782 (not below 1), 1187 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/077-02.e1_deep-down-day-close-rebounds_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/077-02.e1_deep-down-day-close-rebounds_1d`
Measure: `measure.py`
