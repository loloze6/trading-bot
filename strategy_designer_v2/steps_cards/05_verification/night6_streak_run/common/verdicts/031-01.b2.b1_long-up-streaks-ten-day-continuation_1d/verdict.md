---
plan: 031-01.b2.b1_long-up-streaks-ten-day-continuation_1d
idea: 031-01.b2.b1_long-up-streaks-ten-day-continuation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of 10-day excess return (over coin drift) on forecast, pooled non-overlapping grid: 0.000439506; OLS slope t: 0.71537 (threshold: confirm: slope t >= 2 with top-fifth difference > 0; reject: slope t <= -2; otherwise inconclusive)
- Supporting check: mean excess return of top fifth of positive-forecast cases minus rest of positive-forecast cases: 0.0293708, passed: True
- Counts: grid cases: 3616, grid cases with forecast above 0: 1867, top fifth: 373
- Decided by: Slope t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.715 (below 1), 1867 cases (30 needed).
- Reading: Drift is each coin's mean 10-bar return over its grid cases in all windows, the slope comes from an OLS with intercept on all grid cases, and the top fifth is the round(n/5) highest-forecast positive cases (ties kept in time order).
- Size: unusual move +0.10 % (t 0.18, the cases of one day together: 801 days) per case over 10 bars, 0.007 of the coin's usual move (15.31 %); normal drift in its direction +0.95 %, total +1.05 %; 3583 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.715 (below 1), 1867 cases (30 needed)
Plan: `steps_cards/03_test_plan/night6_streak_run/plans/031-01.b2.b1_long-up-streaks-ten-day-continuation_1d.md`
Record: `steps_cards/04_backtest/night6_streak_run/common/backtests/031-01.b2.b1_long-up-streaks-ten-day-continuation_1d`
Measure: `measure.py`
