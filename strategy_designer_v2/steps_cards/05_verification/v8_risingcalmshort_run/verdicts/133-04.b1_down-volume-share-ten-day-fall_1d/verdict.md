---
plan: 133-04.b1_down-volume-share-ten-day-fall_1d
idea: 133-04.b1_down-volume-share-ten-day-fall
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1677 of 1677; 90 % needed).
Evidence:
- Main measure: OLS slope of coin-demeaned 10-bar forward return on abs(forecast), short grid bars: -0.00597183; slope t, cases of the same day pooled (day-clustered): -1.58033 (threshold: slope t <= -2 confirms (with supporting check); t >= +2 rejects; otherwise inconclusive)
- Supporting check: mean short-direction excess return (-excess) > 0: -0.0137406, passed: False
- Counts: independent cases: 160, days: 99
- Decided by: The slope's t (-1.58) lies between -2 and +2.
- Reading: The situation check uses the 10-day close-to-close return recomputed inside each window (close[t]/close[t-10]-1 > 0) with a short forecast, leaving out active bars whose first 10 bars of the window give no 10-day return (regime not checked here); the coin's mean 10-bar return is the mean over all grid bars of all its windows; the slope is ordinary least squares of the excess return on abs(forecast) with an intercept, its standard error clustered by calendar day (G/(G-1) correction); independent cases are grid bars with a negative forecast and a full 10-bar forward return.
- Size: unusual move -0.90 % (t -0.77, the cases of one day together: 206 days) per case over 10 bars, -0.051 of the coin's usual move (16.48 %); normal drift in its direction -1.36 %, total -2.27 %; 258 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.580 (not below 1), 160 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/133-04.b1_down-volume-share-ten-day-fall_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/133-04.b1_down-volume-share-ten-day-fall_1d`
Measure: `measure.py`
