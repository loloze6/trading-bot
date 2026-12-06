---
plan: 032-02.b1_monthly-low-rebound-more-coins_1d
idea: 032-02.b1_monthly-low-rebound-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (209 of 209; 90 % needed).
Evidence:
- Main measure: 3-bar forward return, cases (forecast > 0) minus other falling agitated grid bars (forecast = 0), before costs: -0.00655858; Welch t: -0.630763 (threshold: confirm: Welch t >= 2 with cases' mean above others' and Spearman > 0; reject: Welch t <= -2)
- Supporting check: Spearman correlation of forecast and 3-bar forward return among cases: 0.0395904, passed: True
- Counts: cases on the grid across all coins and windows: 53, other falling agitated grid bars: 735
- Decided by: Welch t is between -2 and 2: inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.631 (below 1), 53 cases (30 needed).
- Reading: Grid bars are positions 0, 3, 6, ... of each window with a full 3-bar forward return inside the window, the regime is read on the grid bar itself, and the plan's 'fewer than 30 cases' rule is applied as the minimum count giving 'not observable'.
- Size: unusual move +2.06 % (t 1.91, the cases of one day together: 54 days) per case over 3 bars, 0.241 of the coin's usual move (8.36 %); normal drift in its direction +0.16 %, total +2.22 %; 77 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.631 (below 1), 53 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/032-02.b1_monthly-low-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/032-02.b1_monthly-low-rebound-more-coins_1d`
Measure: `measure.py`
