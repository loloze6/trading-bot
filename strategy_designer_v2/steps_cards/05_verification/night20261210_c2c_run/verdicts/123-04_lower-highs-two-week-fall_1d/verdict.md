---
plan: 123-04_lower-highs-two-week-fall_1d
idea: 123-04_lower-highs-two-week-fall
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1314 of 1314; 90 % needed).
Evidence:
- Main measure: OLS slope of 14-bar forward excess return on forecast (falling agitated grid bars): -0.000525847; OLS slope t, day-clustered: -0.305193 (threshold: confirm: slope > 0 with t >= 2 (and supporting check passes); reject: slope < 0 with t <= -2)
- Supporting check: |forecast|-weighted mean of return t+1..t+14 minus drift, forecast < 0 grid bars: 0.0394551, passed: False
- Counts: grid cases in regime: 174, grid cases with forecast below 0: 82, distinct days of grid cases with forecast below 0: 42
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.305 (below 1), 42 cases (30 needed).
- Reading: Cases on the same day are summed into one by a day-clustered standard error for the slope (OLS with intercept). The drift is each coin's mean non-overlapping 14-bar return over all its windows and all regimes, and the same 14-bar drift is removed from the t+1..t+14 return. The weights are |forecast|, and the plan's minimum counts, if not met, give 'not observable'.
- Size: unusual move -0.53 % (t -0.37, the cases of one day together: 133 days) per case over 14 bars, -0.030 of the coin's usual move (20.25 %); normal drift in its direction -1.82 %, total -2.35 %; 218 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.305 (below 1), 42 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/123-04_lower-highs-two-week-fall_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/123-04_lower-highs-two-week-fall_1d`
Measure: `measure.py`
