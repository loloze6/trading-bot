---
plan: 058-02.b2_calm-range-position-continues_1d
idea: 058-02.b2_calm-range-position-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (4231 of 4231; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar excess return (minus coin drift) on forecast, non-overlapping grid, forecast != 0: 0.000166641; day-clustered t of the slope: 0.410841 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: grid cases inside the profile: 820, distinct days: 311
- Decided by: Inconclusive rule met: the slope's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction +0.411 (below 1), 820 cases (30 needed).
- Reading: The situation side is the sign of the raw 20-day range position (recomputed from highs/lows/closes where not recorded), and 'cases taken together by day' is read as a day-clustered (CR1) standard error of the OLS slope with an intercept, with drift = the coin's mean 5-bar return on the same grid over all its windows; the plan's 'too few cases' rule is reported as not observable.
- Size: unusual move +0.18 % (t 0.34, the cases of one day together: 531 days) per case over 5 bars, 0.014 of the coin's usual move (11.28 %); normal drift in its direction +0.08 %, total +0.26 %; 844 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.411 (below 1), 820 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b2_calm-range-position-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b2_calm-range-position-continues_1d`
Measure: `measure.py`
