---
plan: 114-06.c1_steady-deep-fall-continues_1d
idea: 114-06.c1_steady-deep-fall-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: clustered-by-date OLS slope of next-28-bar excess return on forecast at grid bar: 0.00386032; date-clustered OLS t: 1.02752 (threshold: confirm: slope > 0 with t >= 2 and check passes; reject: slope < 0 with t <= -2)
- Supporting check: smoothness coefficient t (excess on both post_pipeline values, clustered by date): 1.03906, passed: False
- Counts: grid cases with forecast below 0: 562, distinct dates: 102
- Decided by: Main t between -2 and 2 (or not computable): inconclusive.
- Reading: All grid cases with a valid next-28-bar return enter the regressions (forecast 0 included), the coin's mean 28-bar return is the mean over all its grid cases in all windows, the regressions have an intercept, and t uses date-clustered standard errors (residual x regressor summed per date) with a G/(G-1) correction.
- Size: unusual move +1.60 % (t 0.99, the cases of one day together: 453 days) per case over 28 bars, 0.024 of the coin's usual move (29.90 %); normal drift in its direction -5.16 %, total -3.56 %; 841 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.028 (not below 1), 562 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-06.c1_steady-deep-fall-continues_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-06.c1_steady-deep-fall-continues_1d`
Measure: `measure.py`
