---
plan: 054-02.b1.b1_reclaim-rebound-after-deep-fall_1d
idea: 054-02.b1.b1_reclaim-rebound-after-deep-fall
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (72 of 72; 90 % needed).
Evidence:
- Main measure: mean unusual 5-bar move of the cases (return from signal close minus coin's normal 5-bar drift): 0.0251868; day-clustered t of the mean: 0.982326 (threshold: confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of unusual 5-bar move on forecast at entry: -0.00550055, passed: False
- Counts: cases: 50, distinct days: 32
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.982 (below 1), 50 cases (30 needed).
- Reading: The 30-day low is the lowest low of the 30 bars before the bar inside its window (bars without 30 prior bars in the window are left out of the situation check); cases are bets (forecast rises of at least 2 points on the long side from its lowest level since the last bet), the first per 5-bar grid cell of each window, kept only on bars whose regime_trend is falling and regime_agitation is agitated; the day-clustered t uses the G/(G-1) small-sample factor; minimum counts not reached give 'not observable'.
- Size: unusual move +2.52 % (t 1.00, the cases of one day together: 32 days) per case over 5 bars, 0.220 of the coin's usual move (11.92 %); normal drift in its direction +0.37 %, total +2.89 %; 50 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.982 (below 1), 50 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/054-02.b1.b1_reclaim-rebound-after-deep-fall_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/054-02.b1.b1_reclaim-rebound-after-deep-fall_1d`
Measure: `measure.py`
