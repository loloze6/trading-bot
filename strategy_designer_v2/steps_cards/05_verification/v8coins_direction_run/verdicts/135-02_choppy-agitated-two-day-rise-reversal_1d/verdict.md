---
plan: 135-02_choppy-agitated-two-day-rise-reversal_1d
idea: 135-02_choppy-agitated-two-day-rise-reversal
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (826 of 826; 90 % needed).
Evidence:
- Main measure: slope of 10-bar excess return on forecast (choppy-agitated, forecast < 0, non-overlapping grid): 0.00469317; slope t, cases of the same day summed: 1.86354 (threshold: confirm: slope t >= 2 and mean short-direction excess move > 0; reject: slope t <= -2)
- Supporting check: mean excess 10-bar move in the short direction: 0.0251738, passed: True
- Counts: cases: 93, distinct days: 66
- Decided by: The slope's t is between -2 and 2.
- Reading: Coin's mean 10-bar return is taken over all its non-overlapping grid bars of all windows; the day-clustered t uses OLS with per-day summed score deviations and a G/(G-1) correction; the plan's minimum of 50 cases on 30 distinct days is applied as 'not observable' when unmet; situation check uses the recorded raw rise2d (recomputed from closes where missing), expecting raw > 0 with forecast < 0.
- Size: unusual move +1.16 % (t 0.95, the cases of one day together: 145 days) per case over 10 bars, 0.067 of the coin's usual move (16.61 %); normal drift in its direction -0.95 %, total +0.21 %; 190 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.864 (not below 1), 93 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/135-02_choppy-agitated-two-day-rise-reversal_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/135-02_choppy-agitated-two-day-rise-reversal_1d`
Measure: `measure.py`
