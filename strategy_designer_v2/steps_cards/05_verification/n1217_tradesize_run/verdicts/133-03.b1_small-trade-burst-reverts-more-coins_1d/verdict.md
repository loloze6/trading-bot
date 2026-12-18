---
plan: 133-03.b1_small-trade-burst-reverts-more-coins_1d
idea: 133-03.b1_small-trade-burst-reverts-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean signed excess 2-bar return of non-zero-forecast bars (grid), before costs: 0.00231633; t of the mean, cases of one day summed: 0.994387 (threshold: confirm: mean > 0 with t >= 2 and upper-minus-lower > 0; reject: mean < 0 with t <= -2)
- Supporting check: upper-half minus lower-half mean signed excess return (split at median |forecast|): 0.000693073, passed: True
- Counts: cases: 2653, distinct days: 1063
- Decided by: The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.994 (below 1), 2653 cases (30 needed).
- Reading: The day's move is the close-to-close return (close over open on a window's first bar), the t sums the cases' deviations per UTC day with a G/(G-1) correction, and the median split ranks cases by |forecast| (ties broken by day, coin, window, bar) and puts the smaller half (floor of n/2) below and the rest above.
- Size: unusual move +0.32 % (t 1.55, the cases of one day together: 1607 days) per case over 2 bars, 0.037 of the coin's usual move (7.74 %); normal drift in its direction -0.02 %, total +0.30 %; 3130 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.994 (below 1), 2653 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-03.b1_small-trade-burst-reverts-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-03.b1_small-trade-burst-reverts-more-coins_1d`
Measure: `measure.py`
