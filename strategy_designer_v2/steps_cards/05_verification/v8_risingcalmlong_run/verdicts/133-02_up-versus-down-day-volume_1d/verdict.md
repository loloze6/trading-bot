---
plan: 133-02_up-versus-down-day-volume_1d
idea: 133-02_up-versus-down-day-volume
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1703 of 1703; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-day excess return on forecast, rising calm grid bars: 0.00144163; OLS slope t: 1.89775 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; on at least 30 cases)
- Supporting check: none
- Counts: cases: 616
- Decided by: t = 1.90 lies between -2 and 2 on 616 cases: the inconclusive rule.
- Reading: Grid of positions 0,5,10,... per window keeping only bars with 5 bars ahead in the window, zero forecasts in the regime included as recorded forecasts, coin mean = mean of all its grid 5-day returns over all windows, slope t from ordinary least squares with intercept, and fewer than 30 cases treated as not observable.
- Size: unusual move +2.70 % (t 2.76, the cases of one day together: 261 days) per case over 5 bars, 0.224 of the coin's usual move (11.88 %); normal drift in its direction +0.94 %, total +3.63 %; 329 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.898 (not below 1), 616 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-02_up-versus-down-day-volume_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-02_up-versus-down-day-volume_1d`
Measure: `measure.py`
