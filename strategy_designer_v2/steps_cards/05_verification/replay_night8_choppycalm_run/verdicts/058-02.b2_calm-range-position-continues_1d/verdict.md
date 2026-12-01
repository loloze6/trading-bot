---
plan: 058-02.b2_calm-range-position-continues_1d
idea: 058-02.b2_calm-range-position-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1983 of 1983; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar excess return (minus coin drift) on forecast, non-overlapping grid, forecast != 0: 0.000555498; day-clustered t of the slope: 1.29568 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: grid cases inside the profile: 386, distinct days: 220
- Decided by: Inconclusive rule met: the slope's t lies between -2 and +2.
- Reading: The situation side is the sign of the raw 20-day range position (recomputed from highs/lows/closes where not recorded), and 'cases taken together by day' is read as a day-clustered (CR1) standard error of the OLS slope with an intercept, with drift = the coin's mean 5-bar return on the same grid over all its windows; the plan's 'too few cases' rule is reported as not observable.
- Size: unusual move +0.49 % (t 0.90, the cases of one day together: 310 days) per case over 5 bars, 0.044 of the coin's usual move (10.60 %); normal drift in its direction +0.07 %, total +0.57 %; 386 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.296 (not below 1), 386 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b2_calm-range-position-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/058-02.b2_calm-range-position-continues_1d`
Measure: `measure.py`
