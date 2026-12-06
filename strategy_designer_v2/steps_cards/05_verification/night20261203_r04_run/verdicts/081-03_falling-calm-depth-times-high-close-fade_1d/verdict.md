---
plan: 081-03_falling-calm-depth-times-high-close-fade_1d
idea: 081-03_falling-calm-depth-times-high-close-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (2280 of 2280; 90 % needed).
Evidence:
- Main measure: abs(forecast)-weighted mean unusual next-day move in the short's direction: -0.000172808; t of weighted mean, cases summed per day: -0.123463 (threshold: confirm: mean > 0 with t >= 2 (and supporting check passes); reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move, larger minus smaller abs(forecast) half: -0.00222496, passed: False
- Counts: cases: 2277, distinct days: 934
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.123 (below 1), 2277 cases (30 needed).
- Reading: Situation checked from prices as close location (close-low)/(high-low) >= 0.5 with a negative forecast (bars with high == low count as not in the situation); cases are bars with forecast < 0 that have a next close in the same window; the t clusters weighted deviations by UTC calendar day; the median split puts abs(forecast) strictly above the median in the larger half and the rest in the smaller half, with unweighted means; the plan's minimum counts (100 cases, 50 days) give 'not observable'.
- Size: unusual move -0.06 % (t -0.38, the cases of one day together: 649 days) per case over 1 bars, -0.015 of the coin's usual move (4.73 %); normal drift in its direction -0.06 %, total -0.12 %; 1340 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.123 (below 1), 2277 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/081-03_falling-calm-depth-times-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/081-03_falling-calm-depth-times-high-close-fade_1d`
Measure: `measure.py`
