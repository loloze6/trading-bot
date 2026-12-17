---
plan: 133-03_broken-tested-low-runs-down_1d
idea: 133-03_broken-tested-low-runs-down
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean short-signed unusual 5-bar move of short bets: 0.00819647; t of the mean, cases on the same day pooled: 1.95604 (threshold: confirm: mean > 0 with t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2)
- Supporting check: unusual move, high-touch half minus low-touch half (median split): 0.00472009, passed: True
- Counts: cases: 780, cases on distinct days: 568
- Decided by: The t of the mean short-signed unusual move lies between -2 and 2.
- Reading: A case is the first short bet (rise of -forecast by >= 2 from its trough since the last bet) in each window's 5-bar grid cell, returned over 5 bars from that bet's close; the median split puts counts above the median in the high half and the rest in the low half; the plan's 'fewer than 30 cases on distinct days' is treated as the minimum count (not observable); situation and touch counts use the 90 prior bars inside each window, with a positive recorded raw value accepted where the window start truncates the lookback.
- Size: unusual move +0.82 % (t 1.96, the cases of one day together: 568 days) per case over 5 bars, 0.055 of the coin's usual move (11.99 %); normal drift in its direction -0.63 %, total +0.19 %; 780 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.956 (not below 1), 568 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-03_broken-tested-low-runs-down_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03_broken-tested-low-runs-down_1d`
Measure: `measure.py`
