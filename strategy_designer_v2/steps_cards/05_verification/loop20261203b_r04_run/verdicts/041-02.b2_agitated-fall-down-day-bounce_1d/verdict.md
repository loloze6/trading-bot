---
plan: 041-02.b2_agitated-fall-down-day-bounce_1d
idea: 041-02.b2_agitated-fall-down-day-bounce
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: OLS slope of next-day excess return on forecast (regime bars, forecast > 0): 0.000221359; OLS slope t, day-clustered: 0.888965 (threshold: confirm if slope t >= 2 and mean next-day excess return > 0; reject if slope t <= -2)
- Supporting check: mean next-day excess return > 0: 0.000792874, passed: True
- Counts: distinct days with forecast > 0: 576, cases: 1187
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.889 (below 1), 1187 cases (30 needed).
- Reading: Situation = component raw value > 0 (a down close; recomputed from closes where the raw value is not recorded) with forecast > 0; the minimum of 30 distinct days is counted on the measured cases (falling-agitated regime bars, forecast > 0, next close in the same window); the slope's t uses a day-clustered (CR1) standard error with an intercept in the regression.
- Size: unusual move +0.06 % (t 0.25, the cases of one day together: 427 days) per case over 1 bars, 0.011 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.16 %; 800 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.889 (below 1), 1187 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/041-02.b2_agitated-fall-down-day-bounce_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/041-02.b2_agitated-fall-down-day-bounce_1d`
Measure: `measure.py`
