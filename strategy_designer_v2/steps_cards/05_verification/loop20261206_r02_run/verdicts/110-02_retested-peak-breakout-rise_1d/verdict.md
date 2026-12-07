---
plan: 110-02_retested-peak-breakout-rise_1d
idea: 110-02_retested-peak-breakout-rise
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (642 of 642; 90 % needed).
Evidence:
- Main measure: mean 20-bar unusual move (return minus coin's normal 20-bar drift) per case: 0.0512766; t of the mean, cases of one day taken together: 1.29629 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: slope of unusual move on entry post_pipeline_value of peak_clear: 0.00815524, passed: True
- Counts: cases: 160, distinct days: 134
- Decided by: |t| < 2: neither the confirm nor the reject rule is met.
- Reading: Cases are bets (a long forecast rise of at least 2 points from its low since the last bet) computed on the forecast set to 0 outside rising-calm bars (from regime_trend/regime_agitation), the first per 20-bar grid cell of each window, dropping cases whose 20-bar return would leave the window; drift is the mean of the coin's non-overlapping 20-bar grid returns over all its windows; t clusters deviations by UTC day; fewer than 30 cases or 30 days is reported as not observable.
- Size: unusual move +5.13 % (t 1.30, the cases of one day together: 134 days) per case over 20 bars, 0.140 of the coin's usual move (26.01 %); normal drift in its direction +3.77 %, total +8.90 %; 160 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.296 (not below 1), 160 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/110-02_retested-peak-breakout-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-02_retested-peak-breakout-rise_1d`
Measure: `measure.py`
