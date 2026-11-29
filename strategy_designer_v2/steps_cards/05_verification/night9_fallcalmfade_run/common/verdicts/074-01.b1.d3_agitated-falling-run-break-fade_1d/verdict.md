---
plan: 074-01.b1.d3_agitated-falling-run-break-fade_1d
idea: 074-01.b1.d3_agitated-falling-run-break-fade
fit: exact
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean next-day short-signed excess return on nonzero-forecast bars: 0.00658735; t of the mean (cases summed per day): 1.95663 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: t <= -2)
- Supporting check: OLS slope of short-signed excess on |forecast|: 0.00025328, passed: True
- Counts: cases: 950, distinct days: 337
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: The run break is recomputed from in-window closes (up close after at least two down closes, falling back on a positive recorded run_depth raw value on the first three bars of a window) and the falling-agitated profile is read from the recorded regime being 'mean_reversion' since the 365-day volatility percentile cannot be rebuilt from ~120-bar windows; the main value is the mean per case, its t is the ordinary t of the per-day sums, and the slope is an OLS of per-case short-signed excess on absolute forecast.
- Size: unusual move +0.63 % (t 1.87, the cases of one day together: 330 days) per case over 1 bars, 0.127 of the coin's usual move (4.79 %); normal drift in its direction -0.08 %, total +0.56 %; 930 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.957 (not below 1), 950 cases (30 needed)
Plan: `steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d3_agitated-falling-run-break-fade_1d.md`
Record: `steps_cards/04_backtest/night9_fallcalmfade_run/common/backtests/074-01.b1.d3_agitated-falling-run-break-fade_1d`
Measure: `measure.py`
