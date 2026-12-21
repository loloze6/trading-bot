---
plan: 133-04.c2_lone-fall-continues-choppy_1d
idea: 133-04.c2_lone-fall-continues-choppy
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (641 of 641; 90 % needed).
Evidence:
- Main measure: mean unusual 3-bar move of short cases (signed short): -0.00260655; t of the mean, cases of one day taken together: -0.535586 (threshold: confirm: mean > 0 with t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move, larger half minus smaller half by |forecast|: -0.0187642, passed: False
- Counts: independent case-days: 320, cases: 399
- Decided by: The t of the mean unusual move lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.536 (below 1), 320 cases (30 needed).
- Reading: Cases are short bets (forecast rising in size by at least 2 points from its low on the short side since the last bet), the first per 3-bar grid cell of each window, kept only on bars whose recorded regime_trend is 'choppy'; the day-clustered t sums the cases' deviations from the mean per UTC day; the supporting check splits at the median absolute forecast with the larger half strictly above it; the plan's 30 independent case-days minimum is applied as 'not observable'.
- Size: unusual move -0.26 % (t -0.54, the cases of one day together: 320 days) per case over 3 bars, -0.032 of the coin's usual move (9.28 %); normal drift in its direction -0.40 %, total -0.66 %; 399 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.536 (below 1), 320 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-04.c2_lone-fall-continues-choppy_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-04.c2_lone-fall-continues-choppy_1d`
Measure: `measure.py`
