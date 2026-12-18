---
plan: 133-08.g1.b1_choppy-weekly-lead-more-coins_1d
idea: 133-08.g1.b1_choppy-weekly-lead-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (6325 of 6325; 90 % needed).
Evidence:
- Main measure: mean per-grid-day sum of forecast x (coin next 7d log return - mean other coins' next 7d log return): 0.206877; t of the mean over grid days: 1.79815 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 30 grid days)
- Supporting check: none
- Counts: grid days: 330, cases: 880
- Decided by: The t lies between -2 and 2 (neither confirm nor reject) with at least 30 grid days.
- Reading: Grid is positions 0,7,14,... of each window keeping only those with a full 7 bars ahead, a grid day is the bar's timestamp, the others' mean uses the other coins with both closes present, and choppy means regime_trend == 'choppy' on the grid bar.
- Size: unusual move +0.44 % (t 1.02, the cases of one day together: 701 days) per case over 7 bars, 0.037 of the coin's usual move (14.49 %); normal drift in its direction -0.04 %, total +0.40 %; 970 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.798 (not below 1), 880 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-08.g1.b1_choppy-weekly-lead-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-08.g1.b1_choppy-weekly-lead-more-coins_1d`
Measure: `measure.py`
