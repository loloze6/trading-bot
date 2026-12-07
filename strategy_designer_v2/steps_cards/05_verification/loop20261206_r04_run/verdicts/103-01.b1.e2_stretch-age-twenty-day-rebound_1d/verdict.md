---
plan: 103-01.b1.e2_stretch-age-twenty-day-rebound_1d
idea: 103-01.b1.e2_stretch-age-twenty-day-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1709 of 1709; 90 % needed).
Evidence:
- Main measure: clustered-by-day OLS slope of 20-day excess return on forecast (stretch age): -0.00024524; OLS slope t, clustered by day: -0.0463632 (threshold: confirm: t >= 2 with mean excess > 0 and age slope > 0 with depth; reject: t <= -2)
- Supporting check: age slope with depth below 200-day mean added: None, passed: False
- Counts: independent cases: 76, distinct days: 37, cases with depth below 200-day mean: 0
- Decided by: Inconclusive rule: the main slope's t is -0.05, between -2 and 2.
- Reading: Situation bars are those whose raw stretch_age value is above 0 (the joint below-200-mean and agitated run past its 19-bar offset) with a positive forecast; regime bars are regime_trend == 'falling' and regime_agitation == 'agitated'; cases are grid bars 0,20,40,... of each window with a full 20-bar return inside it; the coin's mean 20-day return is taken on the same grid over all its windows; 'cases on the same day pooled' is read as standard errors clustered by calendar day (CR1); the depth below the 200-day mean is computed only inside a window (windows are never joined), so a case without 200 prior closes in its window has no depth, and a check without enough cases is failed.
- Size: unusual move -1.62 % (t -0.57, the cases of one day together: 48 days) per case over 20 bars, -0.080 of the coin's usual move (26.00 %); normal drift in its direction +3.11 %, total +1.49 %; 63 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction -0.046 (below 1), 0 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/103-01.b1.e2_stretch-age-twenty-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/103-01.b1.e2_stretch-age-twenty-day-rebound_1d`
Measure: `measure.py`
