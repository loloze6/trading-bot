---
plan: 102-02_thinning-pullback-volume-rebound_1d
idea: 102-02_thinning-pullback-volume-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1376 of 1376; 90 % needed).
Evidence:
- Main measure: t of the slope of 5-day excess return on the vol_fade forecast, clustered by day: 0.484413; day-clustered OLS slope t: 0.484413 (threshold: t >= 2 (with supporting check) confirms; t <= -2 rejects; else inconclusive; min 100 grid cases on 60 distinct days)
- Supporting check: forecast-weighted mean 5-day excess return on grid bars with forecast > 0: 0.00419092, passed: True
- Counts: grid cases: 409, distinct days: 207
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.484 (below 1), 409 cases (30 needed).
- Reading: The 10-day closing high is the maximum close of the last 10 bars including the bar, inside the window, with grid bars lacking 10 bars of window history left out; the coin's mean 5-day return is taken on the same non-overlapping grid of all its windows; 'the forecast' in both measures is vol_fade's post_pipeline_value; the day-clustered t uses the cluster-robust sandwich with the usual G/(G-1)*(N-1)/(N-K) correction.
- Size: unusual move -0.36 % (t -0.69, the cases of one day together: 290 days) per case over 5 bars, -0.056 of the coin's usual move (10.58 %); normal drift in its direction +0.85 %, total +0.49 %; 384 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.484 (below 1), 409 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/102-02_thinning-pullback-volume-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/102-02_thinning-pullback-volume-rebound_1d`
Measure: `measure.py`
