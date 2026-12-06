---
plan: 106-01.b2.d3_recent-deep-fall-holding_1d
idea: 106-01.b2.d3_recent-deep-fall-holding
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1950 of 1950; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess return on forecast: 1.54987e-05; slope t, day-clustered: 0.00550796 (threshold: slope t >= 2 confirms (with top-minus-bottom tercile > 0); t <= -2 rejects; 50 grid cases minimum)
- Supporting check: top minus bottom forecast tercile mean excess return: -0.0277264, passed: False
- Counts: grid cases: 185, days: 118, bottom tercile cases: 62, top tercile cases: 61
- Decided by: The slope's t is 0.01, between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.006 (below 1), 61 cases (30 needed).
- Reading: Situation = positive largest one-day fall over the past 10 bars, side long; cases are in-regime grid bars (regime_trend choppy and regime_agitation agitated) at positions 0,10,20,... of each window with forecast > 0; 'cases of one day pooled' is read as a slope t with standard errors clustered by calendar day; terciles are equal-count thirds of the cases sorted by forecast (ties by order); the plan's 'fewer than 50 grid cases' is applied as the minimum count, giving 'not observable'.
- Size: unusual move +0.63 % (t 0.57, the cases of one day together: 129 days) per case over 10 bars, 0.044 of the coin's usual move (15.04 %); normal drift in its direction +1.80 %, total +2.43 %; 158 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.006 (below 1), 61 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/106-01.b2.d3_recent-deep-fall-holding_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.d3_recent-deep-fall-holding_1d`
Measure: `measure.py`
