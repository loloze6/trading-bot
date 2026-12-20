---
plan: 133-02.g2.g1_rising-crowd-burst-rise-continues_1d
idea: 133-02.g2.g1_rising-crowd-burst-rise-continues
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (2399 of 2399; 90 % needed).
Evidence:
- Main measure: mean excess 10-bar return of cases over the coin's mean 10-bar return: 0.0416964; t of the mean, cases summed per day: 3.20394 (threshold: confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2; at least 30 cases on 30 distinct days)
- Supporting check: mean excess return above-median forecast minus below-median: 0.030118, passed: True
- Counts: cases: 773, distinct days: 518
- Decided by: The mean excess 10-bar return is above 0 with t >= 2 and the supporting check passes.
- Reading: Situation checked on active bars where the 3-day return (from closes in the window) and the recorded count/size raw values (recomputed from trade_count and volume when missing) are all computable, expected side long; cases are all bets (forecast rises of >= 2 on its side) taken at the first bet of each 10-bar grid cell of each window, not filtered on regime_trend since the criterion does not ask it; the coin's mean 10-bar return is taken on the same non-overlapping grid over all its windows; the t uses per-day summed deviations (clustered standard error); the supporting check compares cases strictly above vs strictly below the median forecast.
- Size: unusual move +4.17 % (t 3.21, the cases of one day together: 518 days) per case over 10 bars, 0.207 of the coin's usual move (16.50 %); normal drift in its direction +1.54 %, total +5.71 %; 773 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-02.g2.g1_rising-crowd-burst-rise-continues_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/common/backtests/133-02.g2.g1_rising-crowd-burst-rise-continues_1d`
Measure: `measure.py`
