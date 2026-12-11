---
plan: 105-02.b1_fresh-low-rebound-more-coins_1d
idea: 105-02.b1_fresh-low-rebound-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2793 of 2793; 90 % needed).
Evidence:
- Main measure: OLS slope t of coin-demeaned 5-bar excess return on forecast: 0.991727; OLS slope t: 0.991727 (threshold: confirm if slope t >= 2 with supporting check passing; reject if slope t <= -2)
- Supporting check: top minus bottom third mean excess 5-bar return (Welch t = 1.597): 0.0166015, passed: True
- Counts: non-overlapping in-regime samples: 538, top third samples: 179, middle third samples: 179, bottom third samples: 180
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.992 (below 1), 179 cases (30 needed).
- Reading: Samples are grid bars (positions 0,5,10,... of each window) with regime_trend falling and regime_agitation agitated and forecast > 0, the coin mean is over all its grid 5-bar returns in all windows, thirds are equal-count splits of the samples sorted by forecast (ties broken by coin, window, time), and a sample count under the plan's minimums is reported as not observable.
- Size: unusual move -0.38 % (t -0.48, the cases of one day together: 139 days) per case over 5 bars, -0.025 of the coin's usual move (11.59 %); normal drift in its direction +0.45 %, total +0.07 %; 184 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.992 (below 1), 179 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/105-02.b1_fresh-low-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/105-02.b1_fresh-low-rebound-more-coins_1d`
Measure: `measure.py`
