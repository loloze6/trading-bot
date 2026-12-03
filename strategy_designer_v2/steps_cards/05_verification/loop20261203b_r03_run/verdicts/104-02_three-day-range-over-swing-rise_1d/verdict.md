---
plan: 104-02_three-day-range-over-swing-rise_1d
idea: 104-02_three-day-range-over-swing-rise
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2844 of 2844; 90 % needed).
Evidence:
- Main measure: top-third minus bottom-third mean 5-bar forward return (forecast terciles, regime grid bars): 0.0280779; Welch t: 2.25429 (threshold: Welch t >= 2 confirms (with supporting check passing); Welch t <= -2 rejects; otherwise inconclusive)
- Supporting check: top-third mean 5-bar return minus coin's normal 5-bar drift > 0: 0.0125967, passed: True
- Counts: grid cases in regime: 559, grid cases in top third: 186, grid cases in bottom third: 186
- Decided by: Welch t 2.25 >= 2 and the top third beats the coin's normal drift: confirm rule met.
- Reading: Regime bars are those with regime_trend 'rising' and regime_agitation 'agitated'; thirds are the n//3 grid cases with the highest and lowest forecast, pooled over all coins and windows, ties broken by a stable sort in coin, window and time order; the normal drift is each coin's mean non-overlapping 5-bar return over all its windows, subtracted per case.
- Size: unusual move +0.17 % (t 0.19, the cases of one day together: 299 days) per case over 5 bars, 0.021 of the coin's usual move (11.22 %); normal drift in its direction +0.55 %, total +0.73 %; 457 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0338 on the check half (2022 onward) against +0.02808 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/104-02_three-day-range-over-swing-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/104-02_three-day-range-over-swing-rise_1d`
Measure: `measure.py`
