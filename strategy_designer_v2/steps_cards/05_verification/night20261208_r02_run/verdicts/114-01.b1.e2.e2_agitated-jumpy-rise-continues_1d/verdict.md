---
plan: 114-01.b1.e2.e2_agitated-jumpy-rise-continues_1d
idea: 114-01.b1.e2.e2_agitated-jumpy-rise-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (4746 of 4746; 90 % needed).
Evidence:
- Main measure: OLS slope of 14-day excess return on forecast, agitated bars, 14-bar grid: 0.000863435; OLS slope t, SE clustered by day: 0.55774 (threshold: confirm t >= 2 with supporting check passed; reject t <= -2; else inconclusive; < 100 independent cases inconclusive)
- Supporting check: jump_share coefficient t in joint regression on both post_pipeline_values (positive, t >= 1): 0.460554, passed: False
- Counts: independent cases: 178, cases: 639, cases in supporting check: 639
- Decided by: The slope t is between -2 and 2 (the plan's inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.558 (below 1), 178 cases (30 needed).
- Reading: The situation is a positive 28-day rise (rise28 raw > 0, recomputed from closes when not recorded) with a long forecast; the coin's mean 14-day return is taken over the non-overlapping 14-bar grid of all its windows; 'cases of one day pooled' is read as standard errors clustered by UTC day, and the independent cases as the number of distinct days; regressions include an intercept and drop rows with missing values.
- Size: unusual move +0.45 % (t 0.38, the cases of one day together: 303 days) per case over 14 bars, 0.027 of the coin's usual move (19.53 %); normal drift in its direction +1.92 %, total +2.37 %; 441 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.558 (below 1), 178 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-01.b1.e2.e2_agitated-jumpy-rise-continues_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01.b1.e2.e2_agitated-jumpy-rise-continues_1d`
Measure: `measure.py`
