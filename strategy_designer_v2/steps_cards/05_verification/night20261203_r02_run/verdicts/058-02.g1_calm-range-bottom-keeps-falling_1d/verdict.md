---
plan: 058-02.g1_calm-range-bottom-keeps-falling_1d
idea: 058-02.g1_calm-range-bottom-keeps-falling
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1240 of 1240; 90 % needed).
Evidence:
- Main measure: slope of 5-bar excess return on forecast (choppy calm, range_pos <= 0 grid bars): 0.000295988; slope t, clustered by day: 0.310222 (threshold: confirm: slope > 0 with t >= 2 and check passes; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: mean excess 5-bar return where forecast <= -10 below 0: -0.00446353, passed: True
- Counts: grid cases with forecast < 0: 239, distinct days of those cases: 143, grid cases in sample: 239, grid cases with forecast <= -10: 128
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.310 (below 1), 128 cases (30 needed).
- Reading: Situation is raw range_pos < 0 (below the middle) with forecast < 0, raw recomputed from prices where not recorded; the coin's mean 5-bar return is over all its grid bars in all windows; the slope's t uses cluster-robust (by UTC day, CR1) standard errors from OLS with an intercept; the plan's minimum counts give 'not observable' when not reached.
- Size: unusual move +0.57 % (t 0.74, the cases of one day together: 199 days) per case over 5 bars, 0.061 of the coin's usual move (11.05 %); normal drift in its direction -0.33 %, total +0.24 %; 276 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.310 (below 1), 128 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/058-02.g1_calm-range-bottom-keeps-falling_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/058-02.g1_calm-range-bottom-keeps-falling_1d`
Measure: `measure.py`
