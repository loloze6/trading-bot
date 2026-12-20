---
plan: 137-01_deep-heavy-breakout-joint-continuation_4h
idea: 137-01_deep-heavy-breakout-joint-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 3-bar move per case (long), before costs: 0.00118008; t on per-day summed deviations: 1.70867 (threshold: confirm: mean > 0 with t >= 2 over >= 30 distinct days and upper-minus-lower half > 0; reject: mean < 0 with t <= -2 over >= 30 days)
- Supporting check: mean unusual move, upper minus lower half of raw component at signal bar: 0.00498263, passed: True
- Counts: cases: 12609, distinct days with cases: 2847
- Decided by: t is between -2 and 2 (inconclusive rule).
- Reading: A case is the first long bet (forecast rise >= 2 from its lowest level since the last bet, reset to 0 when flat) in each 3-bar grid cell counted from each window's first row, with the forecast-day taken as the signal bar's UTC date; the median split puts raw values above the median in the upper half and the rest in the lower half; the t uses the clustered standard error sqrt(D/(D-1) * sum of squared per-day summed deviations) / number of cases.
- Size: unusual move +0.12 % (t 1.71, the cases of one day together: 2847 days) per case over 3 bars, 0.028 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.20 %; 12609 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.709 (not below 1), 2847 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/137-01_deep-heavy-breakout-joint-continuation_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/137-01_deep-heavy-breakout-joint-continuation_4h`
Measure: `measure.py`
