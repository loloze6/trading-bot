---
plan: 042-01.d1_lower-half-close-rebound_1d
idea: 042-01.d1_lower-half-close-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1214 of 1214; 90 % needed).
Evidence:
- Main measure: OLS slope of excess next-day return on forecast, falling agitated bars pooled: -6.98422e-05; t of the OLS slope: -0.514322 (threshold: confirm if slope t >= 2 with supporting difference > 0; reject if slope t <= -2)
- Supporting check: mean excess next-day return, forecast > 0 minus forecast = 0: -0.000483746, passed: False
- Counts: regime bars: 2407, bars with forecast > 0: 1194, bars with forecast = 0: 1213, independent cases: 2407
- Decided by: The slope's t is between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.514 (below 1), 2407 cases (30 needed).
- Reading: Excess return is the next-day close-to-close return inside the window minus the coin's mean 1-bar return over all its windows and bars, every regime bar is one non-overlapping case for the 1-bar horizon, and the plan's 'below that the result is inconclusive' minimum counts are applied as 'not observable' as the workflow requires.
- Size: unusual move +0.03 % (t 0.13, the cases of one day together: 425 days) per case over 1 bars, 0.004 of the coin's usual move (4.73 %); normal drift in its direction +0.11 %, total +0.14 %; 805 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.514 (below 1), 2407 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/042-01.d1_lower-half-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/042-01.d1_lower-half-close-rebound_1d`
Measure: `measure.py`
