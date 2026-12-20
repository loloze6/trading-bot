---
plan: 134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound_1d
idea: 134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (1891 of 1891; 90 % needed).
Evidence:
- Main measure: slope of drift-adjusted 10-bar short return on |forecast|: 0.00115411; t of the slope (cases of a day summed): 0.921784 (threshold: confirm: slope > 0 with t >= 2 and mean > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean drift-adjusted short return > 0: 0.0113699, passed: True
- Counts: cases: 569, distinct days: 311
- Decided by: Inconclusive: the slope's |t| is below 2. No effect (common/verdicts.md): t in the idea's direction +0.922 (below 1), 569 cases (30 needed).
- Reading: Situation check ignores the regime and leaves out active bars whose 2-bar return cannot be computed inside the window; a short bet is a rise of the forecast's short size of at least 2 points from its lowest short size since the last bet (0 after flat or long); a grid cell's case is its first bet bar with a full 10-bar return in the window; the coin's mean 10-bar return is taken on the non-overlapping grid of all its windows; the slope is pooled OLS of the drift-adjusted short return on |forecast| with its t from residual-score sums per day (day-clustered, factor G/(G-1)); the plan's minimum of 30 cases on 20 days gives 'not observable' when unmet.
- Size: unusual move +1.14 % (t 1.23, the cases of one day together: 311 days) per case over 10 bars, 0.072 of the coin's usual move (16.61 %); normal drift in its direction -0.58 %, total +0.56 %; 569 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.922 (below 1), 569 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.g1.g1.b1.b2.d2_sharper-fall-failed-rebound_1d`
Measure: `measure.py`
