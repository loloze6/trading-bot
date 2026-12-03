---
plan: 103-02.g1.d1_calm-chop-width-short-lift_1d
idea: 103-02.g1.d1_calm-chop-width-short-lift
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1305 of 1305; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean 2-bar excess return of in-regime positive-forecast grid cells: 0.0088431; t of the forecast-weighted mean, cases of one day taken together: 1.73958 (threshold: t >= 2 confirms (with supporting check > 0); t <= -2 rejects; otherwise inconclusive)
- Supporting check: top-third positive-forecast minus zero-forecast mean excess return (in regime): 0.0137078, passed: True
- Counts: positive-forecast grid cells in the regime: 651, distinct days of those cells: 360
- Decided by: The main measure's t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Active bars are those with forecast != 0 and the situation is a recorded raw range excess > 0 (recomputed from high-low over a 20-bar mean including the bar only where not recorded); grid cells start at positions 0,2,4,... of each window and need a close 2 bars later in the same window; the coin's mean 2-bar return is over all its grid cells in all windows; the t of the forecast-weighted mean sums the weighted deviations f*(x-mean) per UTC day of the cell's bar (clustered SE with D/(D-1)); the top third is the ceil(n/3) in-regime positive-forecast cells with the largest forecast, compared with the in-regime cells whose forecast is exactly 0; a missing minimum count gives 'not observable'.
- Size: unusual move +0.21 % (t 0.62, the cases of one day together: 450 days) per case over 2 bars, 0.024 of the coin's usual move (6.76 %); normal drift in its direction +0.19 %, total +0.40 %; 671 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.740 (not below 1), 360 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1_calm-chop-width-short-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-02.g1.d1_calm-chop-width-short-lift_1d`
Measure: `measure.py`
