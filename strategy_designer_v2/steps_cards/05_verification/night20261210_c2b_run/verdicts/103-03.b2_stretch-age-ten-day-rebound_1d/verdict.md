---
plan: 103-03.b2_stretch-age-ten-day-rebound_1d
idea: 103-03.b2_stretch-age-ten-day-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2031 of 2031; 90 % needed).
Evidence:
- Main measure: slope of 10-bar excess return (vs coin mean 10-bar return) on forecast, grid bars with forecast > 0, cases of one day pooled: 0.00144825; OLS slope t (day-pooled cases): 0.442536 (threshold: confirm: slope t >= 2 and book beats holding; reject: slope t <= -2; fewer than 40 independent 10-bar cases: not observable)
- Supporting check: book mean daily return minus holding, regime days: -0.000204938, passed: False
- Counts: independent 10-bar cases (days, cases of one day pooled): 92, 10-bar cases (coin-bars): 190, regime days of the book: 964
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.443 (below 1), 92 cases (30 needed).
- Reading: Situation = bars where the recorded stretch_age raw value is > 0 (close below the 200-day mean and high swing for at least 20 days), long side; cases of one day pooled by averaging forecast and excess return per calendar day and regressing the day means (OLS t), the independent cases being those days; the book's coin-day return is postRebalance_total_value[t+1]/postRebalance_total_value[t]-1 on regime days (regime_trend falling and regime_agitation agitated), holding is close[t+1]/close[t]-1 on the same coin-days.
- Size: unusual move -1.11 % (t -0.57, the cases of one day together: 66 days) per case over 10 bars, -0.076 of the coin's usual move (13.14 %); normal drift in its direction +0.27 %, total -0.84 %; 83 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.443 (below 1), 92 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/103-03.b2_stretch-age-ten-day-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/103-03.b2_stretch-age-ten-day-rebound_1d`
Measure: `measure.py`
