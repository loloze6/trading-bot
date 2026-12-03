---
plan: 096-02_rally-share-of-gap-fades_1d
idea: 096-02_rally-share-of-gap-fades
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (5882 of 5882; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-bar forward return on gap_closed raw share: 0.0201126; OLS slope t: 1.35347 (threshold: slope t <= -2 confirms (with supporting check), t >= +2 rejects, otherwise inconclusive; at least 30 non-overlapping in-regime cases)
- Supporting check: mean excess 5-bar return in the short's direction > 0: -0.00168832, passed: False
- Counts: non-overlapping in-regime cases: 1146
- Decided by: The slope's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction -1.353 (below 1), 1146 cases (30 needed).
- Reading: The situation is a recorded gap_closed share in 0..1 on a short forecast; the coin's mean 5-bar return is taken over each coin's non-overlapping 5-bar grid of all its windows; the regression is pooled over all coins and windows with an intercept, and the minimum count is the number of in-regime nonzero-forecast grid cases with a forward return and a share.
- Size: unusual move +0.28 % (t 0.48, the cases of one day together: 506 days) per case over 5 bars, 0.029 of the coin's usual move (11.22 %); normal drift in its direction -0.39 %, total -0.11 %; 932 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.353 (below 1), 1146 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/096-02_rally-share-of-gap-fades_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/096-02_rally-share-of-gap-fades_1d`
Measure: `measure.py`
