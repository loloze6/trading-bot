---
plan: 103-02.b1.d3_convex-sharp-fall-rebound_1d
idea: 103-02.b1.d3_convex-sharp-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (970 of 970; 90 % needed).
Evidence:
- Main measure: top-third mean excess next-day return (cases: forecast rises >= 2 in choppy agitated regime): 0.010766; t of the mean, cases of one day as one: 1.95395 (threshold: confirm: mean > 0 with t >= 2 and top minus bottom > 0; reject: mean < 0 with t <= -2; else inconclusive)
- Supporting check: top-third minus bottom-third mean excess next-day return: 0.0121407, passed: True
- Counts: cases in total: 588, cases in the top third: 196, days of the top-third cases: 167
- Decided by: The top-third t lies between -2 and 2 (or its sign disagrees with its mean): any other result.
- Reading: Situation = close below the previous close (and a non-zero raw scaled fall where recorded), long side; cases = bets per the holding-period rule with regime_trend choppy and regime_agitation agitated on the case bar; top/bottom thirds = the floor(n/3) largest/smallest forecasts at the case bar (stable sort); day-clustered t sums deviations per UTC day; fewer than the plan's minimum counts gives 'not observable'.
- Size: unusual move +0.45 % (t 1.48, the cases of one day together: 420 days) per case over 1 bars, 0.100 of the coin's usual move (4.73 %); normal drift in its direction +0.18 %, total +0.63 %; 588 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.954 (not below 1), 167 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/103-02.b1.d3_convex-sharp-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/103-02.b1.d3_convex-sharp-fall-rebound_1d`
Measure: `measure.py`
