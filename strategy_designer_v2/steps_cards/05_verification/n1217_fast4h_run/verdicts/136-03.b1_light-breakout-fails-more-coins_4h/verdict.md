---
plan: 136-03.b1_light-breakout-fails-more-coins_4h
idea: 136-03.b1_light-breakout-fails-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual short-side 3-bar move after short bets (minus coin drift): 0.00120696; t of the mean, cases of one day together: 1.76869 (threshold: confirm: mean > 0 with day-clustered t >= 2 and check passes; reject: mean < 0 with t <= -2)
- Supporting check: lighter half minus heavier half (split at median |forecast|): 0.0012716, passed: True
- Counts: cases: 5034, distinct days with cases: 1952
- Decided by: t lies between -2 and 2, meeting neither the confirm nor the reject rule.
- Reading: Situation bars recomputed per window from prices (close above max high of prior 6 bars; volume ratio from recorded log value where present, else volume over prior-30-bar mean), active bars lacking that history excluded from the check; a case is the first short bet (|forecast| rising >= 2 from its lowest since last short bet, reset at flat/long) in each 3-bar grid cell from each window's first row; t clusters deviations by UTC day with G/(G-1) correction; the median split sorts cases by |forecast| (ties by time) into the lower half (heavier) and upper half (lighter); minimum counts unmet give 'not observable'.
- Size: unusual move +0.12 % (t 1.77, the cases of one day together: 1952 days) per case over 3 bars, 0.029 of the coin's usual move (3.81 %); normal drift in its direction -0.08 %, total +0.04 %; 5034 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.769 (not below 1), 1952 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/136-03.b1_light-breakout-fails-more-coins_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/136-03.b1_light-breakout-fails-more-coins_4h`
Measure: `measure.py`
