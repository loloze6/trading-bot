---
plan: 133-01.c2_calm-broad-week-falls-extend_1d
idea: 133-01.c2_calm-broad-week-falls-extend
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (4326 of 4326; 90 % needed).
Evidence:
- Main measure: mean sign-flipped excess 10-bar return after short bets (coin falls further than its drift): 0.00329066; t of the mean, cases of one day together: 0.353715 (threshold: confirm: mean > 0 with day-clustered t >= 2 and positive slope; reject: t <= -2)
- Supporting check: OLS slope of sign-flipped excess 10-bar return on share of other coins that fell: 0.0442707, passed: True
- Counts: independent case-days: 272, cases: 811, active bars: 4326
- Decided by: The t of the mean excess fall lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.354 (below 1), 272 cases (30 needed).
- Reading: Situation from the coin's 5-bar close return inside the window and the recorded broad_fall raw value (centred share + 0.5, recomputed from other_close columns where not recorded), bars whose 5-bar return cannot be computed inside the window left out of the agreement; a case is the first short bet (forecast magnitude up >= 2 from its lowest level since the last bet, reset at 0) in each 10-bar grid cell of a window; drift is the coin's mean of non-overlapping 10-bar returns over all its windows; the t clusters deviations summed per UTC day with a D/(D-1) correction; the minimum of 30 is read as distinct case-days and a shortfall gives 'not observable'.
- Size: unusual move +0.33 % (t 0.35, the cases of one day together: 272 days) per case over 10 bars, 0.023 of the coin's usual move (16.47 %); normal drift in its direction -0.80 %, total -0.47 %; 811 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.354 (below 1), 272 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-01.c2_calm-broad-week-falls-extend_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-01.c2_calm-broad-week-falls-extend_1d`
Measure: `measure.py`
