---
plan: 103-01.b1_stretch-age-on-more-coins_1d
idea: 103-01.b1_stretch-age-on-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1902 of 1902; 90 % needed).
Evidence:
- Main measure: Welch t of older-half minus younger-half mean 5-bar excess return (split at median stretch_age): 0.0159983; Welch t: 1.55487 (threshold: confirm: t >= 2 and older-half mean excess > 0; reject: t <= -2; else inconclusive)
- Supporting check: older half mean excess 5-bar return > 0: 0.0172952, passed: True
- Counts: grid cases: 365, older half cases: 182, younger half cases: 183, older half coins: 11, younger half coins: 12
- Decided by: Welch t is between -2 and 2.
- Reading: Cases are grid bars (positions 0,5,10,... of each window) with regime_trend 'falling', regime_agitation 'agitated' and forecast > 0; the older half is stretch_age raw strictly above the median and the younger half at or below it; the 3-coin minimum is applied to each half.
- Size: unusual move -0.54 % (t -0.49, the cases of one day together: 77 days) per case over 5 bars, -0.041 of the coin's usual move (11.37 %); normal drift in its direction +0.66 %, total +0.12 %; 100 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.555 (not below 1), 182 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/103-01.b1_stretch-age-on-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/103-01.b1_stretch-age-on-more-coins_1d`
Measure: `measure.py`
