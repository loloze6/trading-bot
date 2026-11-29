---
plan: 091-01.c1.c1_agitated-falling-month-jumps-fade_1d
idea: 091-01.c1.c1_agitated-falling-month-jumps-fade
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean short-direction 3-day excess return (return minus normal 3-day drift, signed short): 0.00607825; t of the mean, cases of one day taken together: 1.4895 (threshold: confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of short-direction excess return on abs forecast: 0.0012494, passed: True
- Counts: distinct case days: 520, cases: 1210
- Decided by: t between -2 and 2, which the plan calls inconclusive.
- Reading: Situation taken as regime == mean_reversion (the detector's 30-day fall plus agitated profile) on an up day (jump raw > 0) with a short forecast; a case is the first short bet (|forecast| rise >= 2 points from its low since the last bet) in each 3-bar grid cell of a window, its return taken over 3 bars inside the window, the drift the mean of the coin's non-overlapping 3-bar grid returns over all its windows, and the slope the OLS slope on abs forecast.
- Size: unusual move +0.61 % (t 1.49, the cases of one day together: 520 days) per case over 3 bars, 0.069 of the coin's usual move (8.38 %); normal drift in its direction -0.28 %, total +0.33 %; 1210 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.490 (not below 1), 520 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/091-01.c1.c1_agitated-falling-month-jumps-fade_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-01.c1.c1_agitated-falling-month-jumps-fade_1d`
Measure: `measure.py`
