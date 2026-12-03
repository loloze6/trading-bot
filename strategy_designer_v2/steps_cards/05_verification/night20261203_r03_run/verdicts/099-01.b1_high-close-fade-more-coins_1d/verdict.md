---
plan: 099-01.b1_high-close-fade-more-coins_1d
idea: 099-01.b1_high-close-fade-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2952 of 2952; 90 % needed).
Evidence:
- Main measure: Welch t of top minus bottom |forecast| tercile mean 2-day return (rising calm, 2-bar grid): -0.0058825; Welch t: -1.81929 (threshold: confirm: t <= -2 with middle tercile between; reject: t >= +2; otherwise inconclusive)
- Supporting check: middle tercile mean between bottom and top: -0.00126786, passed: False
- Counts: grid cases bottom tercile: 482, grid cases middle tercile: 460, grid cases top tercile: 506, grid cases total: 1448
- Decided by: The top-minus-bottom t lies between -2 and +2 (or is undefined), which the plan calls inconclusive.
- Reading: Terciles of |forecast| are assigned within each coin-window (rank-based, ties broken by time order) among its rising-calm grid bars, then pooled across coin-windows for the Welch t, following the plan's 'comparing within one coin-period'; the grid is positions 0, 2, 4, ... of each window's rows, a bar is in the regime when regime_trend is 'rising' and regime_agitation is 'calm', and 'between' allows either order.
- Size: unusual move +0.02 % (t 0.08, the cases of one day together: 646 days) per case over 2 bars, 0.020 of the coin's usual move (6.69 %); normal drift in its direction -0.28 %, total -0.26 %; 1084 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.819 (not below 1), 460 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/099-01.b1_high-close-fade-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/099-01.b1_high-close-fade-more-coins_1d`
Measure: `measure.py`
