---
plan: 133-01.b1.b1_fast-drop-through-tested-low_1d
idea: 133-01.b1.b1_fast-drop-through-tested-low
fit: exact
status: no effect
---
Situation check: 93 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (1089 of 1089; 90 % needed).
Evidence:
- Main measure: mean unusual 5-bar move of short bets (short direction, drift removed): 0.0053577; t with same-day cases clustered: 0.870383 (threshold: confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move, larger-|forecast| half minus smaller half: 0.0136041, passed: True
- Counts: cases: 394, independent cases (days): 280
- Decided by: The t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.870 (below 1), 280 cases (30 needed).
- Reading: Swing lows are bars whose low is at or below the 2 lows on each side, counted from the window's own bars (confirmed 2 bars later, last 90 bars), the level and nearness checked only on active bars with a full 90-bar history in the window (elsewhere only the 5-day fall and the short side); a case is the first short bet (forecast magnitude rising at least 2 points from its lowest since the last bet) in each 5-bar grid cell of a window, all such bets kept whatever their regime, the clustered t uses per-day summed deviations with a G/(G-1) correction, the supporting split puts cases above the median absolute forecast in the larger half, and the plan's 'fewer than 30 days' is treated as the minimum count giving 'not observable'.
- Size: unusual move +0.54 % (t 0.87, the cases of one day together: 280 days) per case over 5 bars, 0.034 of the coin's usual move (11.99 %); normal drift in its direction -0.54 %, total +0.00 %; 394 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.870 (below 1), 280 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-01.b1.b1_fast-drop-through-tested-low_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-01.b1.b1_fast-drop-through-tested-low_1d`
Measure: `measure.py`
