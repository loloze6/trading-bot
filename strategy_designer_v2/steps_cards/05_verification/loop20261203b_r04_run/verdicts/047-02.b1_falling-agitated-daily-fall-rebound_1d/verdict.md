---
plan: 047-02.b1_falling-agitated-daily-fall-rebound_1d
idea: 047-02.b1_falling-agitated-daily-fall-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: t of the mean daily sum of forecast x next-day excess return: 0.0305627; t of the mean (per day): 0.771404 (threshold: confirm if t >= 2 (with top-minus-bottom > 0); reject if t <= -2)
- Supporting check: top-third minus bottom-third mean next-day excess return (Welch t 1.916): 0.00591253, passed: True
- Counts: positive-forecast bars: 1187, distinct days: 576
- Decided by: The main t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.771 (below 1), 576 cases (30 needed).
- Reading: The situation is a raw one-day return below 0 with a positive forecast (regime left to its own check); the main measure uses bars with regime_trend 'falling' and regime_agitation 'agitated', forecast > 0 and a next close in the same window, the coin's mean being its mean next-day return over all its windows; thirds are taken by rank of the pooled positive forecasts (ties broken by coin then time); the plan's minimum counts, counted on those bars, give 'not observable' when not reached.
- Size: unusual move +0.01 % (t 0.04, the cases of one day together: 406 days) per case over 1 bars, 0.001 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.11 %; 756 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.771 (below 1), 576 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/047-02.b1_falling-agitated-daily-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/047-02.b1_falling-agitated-daily-fall-rebound_1d`
Measure: `measure.py`
