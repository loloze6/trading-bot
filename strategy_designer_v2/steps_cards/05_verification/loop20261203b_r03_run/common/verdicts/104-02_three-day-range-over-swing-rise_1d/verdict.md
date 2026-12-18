---
plan: 104-02_three-day-range-over-swing-rise_1d
idea: 104-02_three-day-range-over-swing-rise
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (7199 of 7199; 90 % needed).
Evidence:
- Main measure: top-third minus bottom-third mean 5-bar forward return (forecast terciles, regime grid bars): 0.0140708; Welch t: 1.60592 (threshold: Welch t >= 2 confirms (with supporting check passing); Welch t <= -2 rejects; otherwise inconclusive)
- Supporting check: top-third mean 5-bar return minus coin's normal 5-bar drift > 0: 0.0103297, passed: True
- Counts: grid cases in regime: 1406, grid cases in top third: 468, grid cases in bottom third: 468
- Decided by: Welch t 1.61 between -2 and 2: inconclusive rule.
- Reading: Regime bars are those with regime_trend 'rising' and regime_agitation 'agitated'; thirds are the n//3 grid cases with the highest and lowest forecast, pooled over all coins and windows, ties broken by a stable sort in coin, window and time order; the normal drift is each coin's mean non-overlapping 5-bar return over all its windows, subtracted per case.
- Size: unusual move +0.40 % (t 0.59, the cases of one day together: 637 days) per case over 5 bars, 0.032 of the coin's usual move (11.90 %); normal drift in its direction +0.66 %, total +1.06 %; 1171 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.606 (not below 1), 468 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/104-02_three-day-range-over-swing-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/common/backtests/104-02_three-day-range-over-swing-rise_1d`
Measure: `measure.py`
