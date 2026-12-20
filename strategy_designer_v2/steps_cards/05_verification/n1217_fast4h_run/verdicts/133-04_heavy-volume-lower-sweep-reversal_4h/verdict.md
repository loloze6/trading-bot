---
plan: 133-04_heavy-volume-lower-sweep-reversal_4h
idea: 133-04_heavy-volume-lower-sweep-reversal
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of 3-bar excess return on forecast (vol_ratio post_pipeline_value): -1.3625e-05; slope t, cases clustered by day: -0.159279 (threshold: confirm: slope > 0 with day-clustered t >= 2 (and top-third mean excess > 0); reject: slope < 0 with t <= -2)
- Supporting check: mean excess 3-bar return of top third of forecast > 0: -0.00105944, passed: False
- Counts: cases across all coins and windows: 16196, days the cases fall on: 3027, top-third cases: 5399
- Decided by: The slope's |t| is below 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.159 (below 1), 3027 cases (30 needed).
- Reading: Sweep bars are rebuilt per window as low[t] < min(low[t-6..t-1]) and close[t] >= that low, active bars without 6 prior rows in their window are left out of the agreement; one case per 3-bar grid cell from each window's first row (the first nonzero-forecast bar in the cell), coin mean = mean of the non-overlapping grid 3-bar returns over all its windows, t from a day-clustered (UTC date) sandwich variance with the G/(G-1)*(N-1)/(N-K) correction, and the top third = the ceil(n/3) cases with the largest forecast.
- Size: unusual move -0.10 % (t -1.62, the cases of one day together: 2955 days) per case over 3 bars, -0.026 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total -0.02 %; 14824 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.159 (below 1), 3027 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-04_heavy-volume-lower-sweep-reversal_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-04_heavy-volume-lower-sweep-reversal_4h`
Measure: `measure.py`
