---
plan: 047-03.c1.b1_rally-near-high-fade-more-coins_1d
idea: 047-03.c1.b1_rally-near-high-fade-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1298 of 1298; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-bar forward excess return (minus coin's normal 3-bar drift) on forecast: 0.000876218; slope t, day-clustered: 1.07485 (threshold: day-clustered slope t >= +2 with supporting mean > 0 confirms; t <= -2 rejects; else inconclusive; at least 100 cases over at least 60 distinct days)
- Supporting check: mean excess 3-bar return in the short direction: -0.000633403, passed: False
- Counts: cases: 448, distinct days: 178
- Decided by: Slope t lies between -2 and +2 (inconclusive rule).
- Reading: Situation bars are bars whose close is above the prior close in the same window, with a negative forecast; a window's first bar (no prior close in the window) is left out of the agreement share; the slope t is an OLS slope with day-clustered (CR1) standard errors; the normal drift is the coin's mean non-overlapping 3-bar return over all its windows; the plan's minimum counts, if not reached, give 'not observable'.
- Size: unusual move -0.30 % (t -0.63, the cases of one day together: 321 days) per case over 3 bars, -0.037 of the coin's usual move (8.96 %); normal drift in its direction -0.35 %, total -0.65 %; 650 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.075 (not below 1), 448 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/047-03.c1.b1_rally-near-high-fade-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/047-03.c1.b1_rally-near-high-fade-more-coins_1d`
Measure: `measure.py`
