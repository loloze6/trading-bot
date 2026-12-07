---
plan: 110-02.e2_decisive-new-high-short-follow_1d
idea: 110-02.e2_decisive-new-high-short-follow
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (358 of 358; 90 % needed).
Evidence:
- Main measure: mean excess 10-bar return of the bets over the coin's mean 10-bar return: 0.0845633; t of the mean, cases of one day taken together: 2.58939 (threshold: confirm t >= 2 (cases of one day together) with upper-minus-lower forecast half > 0; reject t <= -2)
- Supporting check: upper-half minus lower-half mean excess return (median forecast split): -0.0616986, passed: False
- Counts: cases: 78, distinct days: 69
- Decided by: t >= 2 but the upper-half minus lower-half difference is at or below 0, which the plan calls inconclusive.
- Reading: A case is the first bet (a rise of the long forecast of at least 2 points from its lowest level since the last bet, from 0 after a flat) in each non-overlapping 10-bar grid cell of a window, with its 10-bar return taken inside the window; the coin's mean is over its grid bars 0,10,20,... of all windows; the day t clusters case deviations summed per UTC day; the median split puts forecasts above the median in the upper half and the rest in the lower half; the situation is a recorded (or, if missing, recomputed) margin above 0 with a positive forecast.
- Size: unusual move +8.46 % (t 2.61, the cases of one day together: 69 days) per case over 10 bars, 0.488 of the coin's usual move (16.91 %); normal drift in its direction +1.91 %, total +10.36 %; 78 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.589 (not below 1), 78 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/110-02.e2_decisive-new-high-short-follow_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-02.e2_decisive-new-high-short-follow_1d`
Measure: `measure.py`
