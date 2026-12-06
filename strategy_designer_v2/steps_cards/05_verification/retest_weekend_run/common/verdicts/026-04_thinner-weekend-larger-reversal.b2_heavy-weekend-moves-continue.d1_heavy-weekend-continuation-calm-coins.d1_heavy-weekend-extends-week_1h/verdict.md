---
plan: 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d1_heavy-weekend-extends-week_1h
idea: 026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d1_heavy-weekend-extends-week
fit: exact
status: confirmed
---
Situation check: 91 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean signed excess 48-bar return: 0.00735016; t of the mean: 2.25177 (threshold: confirm: mean > 0 with t >= 2 (and rank correlation > 0); reject: mean < 0 with t <= -2)
- Supporting check: Spearman of abs(forecast) vs signed excess return: 0.0462135, passed: True
- Counts: cases: 993
- Decided by: The mean signed excess return is above 0 with t >= 2 and the rank correlation is above 0.
- Reading: The Monday 00:00 case bar is the bar closing at Monday 00:00 UTC, accepted as the bar stamped Sunday 23:00 or Monday 00:00 because the record's timestamp convention may differ, with the situation computed from prices on that bar (48-bar return, 120-bar return ending 48 bars earlier, mean volume of the last 48 bars over bars t-167..t-48), and the coin's mean 48-bar return is taken on the non-overlapping 48-bar grid of all its windows pooled.
- Size: unusual move +0.74 % (t 1.35, the cases of one day together: 320 days) per case over 48 bars, 0.089 of the coin's usual move (7.67 %); normal drift in its direction +0.10 %, total +0.83 %; 977 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/retest_weekend_run/plans/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d1_heavy-weekend-extends-week_1h.md`
Record: `steps_cards/04_backtest/retest_weekend_run/common/backtests/026-04_thinner-weekend-larger-reversal.b2_heavy-weekend-moves-continue.d1_heavy-weekend-continuation-calm-coins.d1_heavy-weekend-extends-week_1h`
Measure: `measure.py`
