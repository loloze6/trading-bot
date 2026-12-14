---
plan: 126-02_calm-uptrend-quiet-run-fade_1d
idea: 126-02_calm-uptrend-quiet-run-fade
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1774 of 1774; 90 % needed).
Evidence:
- Main measure: mean excess 2-day fall after short cases (coin's 2-day return minus its mean, short direction): 0.00597446; t of the mean, cases of one day taken together: 2.09503 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess fall on |forecast|: -0.000819173, passed: False
- Counts: independent cases (days): 457, cases: 872
- Decided by: t >= 2 but the slope on |forecast| is not positive (inconclusive rule).
- Reading: Raw run length is read from the recorded run_length last_history_value and recomputed from volume (20-day mean including the current bar) where not recorded; the t sums case deviations per calendar day (UTC) with a G/(G-1) correction; the slope is ordinary least squares of excess fall on |forecast| over all cases; the 30-case minimum is counted in distinct days.
- Size: unusual move +0.86 % (t 3.28, the cases of one day together: 498 days) per case over 2 bars, 0.130 of the coin's usual move (7.25 %); normal drift in its direction -0.33 %, total +0.53 %; 734 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.095 (not below 1), 457 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/126-02_calm-uptrend-quiet-run-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/126-02_calm-uptrend-quiet-run-fade_1d`
Measure: `measure.py`
