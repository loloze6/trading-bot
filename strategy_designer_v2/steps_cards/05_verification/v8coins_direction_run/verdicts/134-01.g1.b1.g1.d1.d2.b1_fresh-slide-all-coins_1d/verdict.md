---
plan: 134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins_1d
idea: 134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (102 of 102; 90 % needed).
Evidence:
- Main measure: mean short-direction 20-bar return of short bets minus coin's mean 20-bar return: 0.0583269; t of the mean, cases of one day summed: 2.00091 (threshold: confirm: mean > 0 with t >= 2 and supporting difference > 0; reject: mean < 0 with t <= -2; fewer than 30 cases: not observable)
- Supporting check: mean excess of larger-|forecast| half minus smaller half: None, passed: False
- Counts: cases: 75, days: 43
- Decided by: The t is 2 or more but the supporting difference is not above 0, which the plan calls inconclusive.
- Reading: A case is the first short bet (forecast deepening by >= 2 points from its shallowest short level since the last bet, reset at flat) in each 20-bar grid cell counted from each window's first row, its return taken from the bet bar's close to 20 bars later inside the window; the coin's mean 20-bar return uses the non-overlapping grid of all its windows; t uses a day-clustered standard error (deviations summed per timestamp, with D/(D-1) correction); the larger half is |forecast| above the median, the smaller half at or below it; the situation check treats a nonzero positive raw component value with the close below the close two bars back as the situation.
- Size: unusual move +5.83 % (t 2.02, the cases of one day together: 43 days) per case over 20 bars, 0.251 of the coin's usual move (24.27 %); normal drift in its direction -1.65 %, total +4.18 %; 75 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.001 (not below 1), 75 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins_1d`
Measure: `measure.py`
