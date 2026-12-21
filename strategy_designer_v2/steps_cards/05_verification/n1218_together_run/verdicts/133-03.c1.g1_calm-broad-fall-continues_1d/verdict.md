---
plan: 133-03.c1.g1_calm-broad-fall-continues_1d
idea: 133-03.c1.g1_calm-broad-fall-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (4268 of 4268; 90 % needed).
Evidence:
- Main measure: mean short-signed excess 5-day return over the coin's mean 5-day return: 0.00121698; t of the mean, cases summed per day: 0.183338 (threshold: confirm: mean > 0 with t >= 2 and slope < 0; reject: mean < 0 with t <= -2)
- Supporting check: slope of excess 5-day return on other coins' fall share: -0.0288431, passed: True
- Counts: cases: 813, distinct days: 191
- Decided by: Inconclusive: t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.183 (below 1), 813 cases (30 needed).
- Reading: The coin's 3-day return is rebuilt from closes and the other coins' fall share is the recorded broad_fall last_history_value + 0.5 (else rebuilt from other_close_k as the share of available others with a 3-day return below 0), active bars whose 3-day returns cannot be computed inside the window are left out of the agreement; the excess return in the slope is unflipped (r5 minus the coin's mean 5-day grid return over all windows), the t clusters cases by UTC day with a G/(G-1) correction, and the plan's 'fewer than 30 cases over 20 days' is treated as the minimum count (not observable).
- Size: unusual move +0.06 % (t 0.12, the cases of one day together: 400 days) per case over 5 bars, 0.004 of the coin's usual move (11.90 %); normal drift in its direction -0.49 %, total -0.43 %; 1428 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.183 (below 1), 813 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-03.c1.g1_calm-broad-fall-continues_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-03.c1.g1_calm-broad-fall-continues_1d`
Measure: `measure.py`
