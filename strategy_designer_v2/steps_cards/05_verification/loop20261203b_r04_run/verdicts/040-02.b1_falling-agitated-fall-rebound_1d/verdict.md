---
plan: 040-02.b1_falling-agitated-fall-rebound_1d
idea: 040-02.b1_falling-agitated-fall-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (in-regime, forecast > 0): 0.000282958; slope t, day-clustered SE: 0.893606 (threshold: confirm: slope t >= 2 and top-third mean excess > 0; reject: slope t <= -2; else inconclusive)
- Supporting check: mean next-day excess return, top third by forecast: 0.00376542, passed: True
- Counts: bars with forecast > 0: 1187, distinct days: 576
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.894 (below 1), 576 cases (30 needed).
- Reading: The coin's mean daily return is the mean of all its in-window next-day returns over all its windows; the slope is pooled OLS with intercept over all coins, t with day-clustered standard errors (CR1 small-sample factor); the top third is the n//3 sample bars with the largest forecast.
- Size: unusual move +0.01 % (t 0.04, the cases of one day together: 406 days) per case over 1 bars, 0.001 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.11 %; 756 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.894 (below 1), 576 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/040-02.b1_falling-agitated-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/040-02.b1_falling-agitated-fall-rebound_1d`
Measure: `measure.py`
