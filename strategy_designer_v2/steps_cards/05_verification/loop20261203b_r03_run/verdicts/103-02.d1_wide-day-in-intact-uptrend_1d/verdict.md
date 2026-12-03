---
plan: 103-02.d1_wide-day-in-intact-uptrend_1d
idea: 103-02.d1_wide-day-in-intact-uptrend
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1556 of 1556; 90 % needed).
Evidence:
- Main measure: mean excess 5-bar return, top third minus bottom third of forecast: 0.02252; Welch t: 1.37895 (threshold: Welch t >= 2 confirms (with supporting check), t <= -2 rejects, otherwise inconclusive)
- Supporting check: mean excess 5-bar return of top-third cases whose signal day closed below the prior close > 0: -0.0220142, passed: False
- Counts: independent cases (non-zero forecast, 5-bar grid): 306, cases in top third: 102, cases in bottom third: 102, top-third cases with a down signal day: 44
- Decided by: Welch t = 1.38 lies between -2 and 2: inconclusive by the plan's rule.
- Reading: Situation computed from closes inside each window (close[t]/close[t-20]-1 > 0, long side), active bars within the first 20 rows of a window (where it cannot be computed without crossing windows) left out of the agreement; cases pooled over all coins and windows, thirds formed by rank of the forecast (stable order, n//3 cases in the top and bottom thirds); the coin's mean 5-bar return taken on the same non-overlapping grid over all its windows; 'closed below the prior close' compares close[t] with close[t-1] in the same window; the plan's minimum of 30 cases per third is applied as 'not observable'.
- Size: unusual move -0.40 % (t -0.44, the cases of one day together: 279 days) per case over 5 bars, -0.024 of the coin's usual move (11.22 %); normal drift in its direction +0.57 %, total +0.16 %; 374 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.379 (not below 1), 44 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-02.d1_wide-day-in-intact-uptrend_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-02.d1_wide-day-in-intact-uptrend_1d`
Measure: `measure.py`
