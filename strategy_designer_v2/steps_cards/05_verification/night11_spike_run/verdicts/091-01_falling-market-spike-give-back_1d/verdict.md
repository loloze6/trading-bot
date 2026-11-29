---
plan: 091-01_falling-market-spike-give-back_1d
idea: 091-01_falling-market-spike-give-back
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 3-bar move of the short cases: 0.00148302; t of the mean, cases of one day summed: 0.549513 (threshold: t >= 2 with a positive mean confirms (with size check); t <= -2 with a negative mean rejects)
- Supporting check: mean unusual move, larger-rise half minus smaller-rise half: -0.00125244, passed: False
- Counts: distinct days with cases: 1015, cases: 2936
- Decided by: The t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction +0.550 (below 1), 1015 cases (30 needed).
- Reading: Falling profile read as the regime with a strategy ('unknown') and up day as a positive raw rise_usual; a case is the first short bet (forecast rise of >= 2 points) in each 3-bar grid cell from the window's first row, the larger-rise half is the cases with absolute forecast strictly above the median, and the plan's 'fewer than 30 distinct days' minimum is reported as not observable.
- Size: unusual move +0.15 % (t 0.55, the cases of one day together: 1015 days) per case over 3 bars, 0.013 of the coin's usual move (9.13 %); normal drift in its direction -0.26 %, total -0.11 %; 2936 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.550 (below 1), 1015 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/091-01_falling-market-spike-give-back_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-01_falling-market-spike-give-back_1d`
Measure: `measure.py`
