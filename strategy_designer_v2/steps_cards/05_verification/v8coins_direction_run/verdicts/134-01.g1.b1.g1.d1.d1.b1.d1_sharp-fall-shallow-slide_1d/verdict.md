---
plan: 134-01.g1.b1.g1.d1.d1.b1.d1_sharp-fall-shallow-slide_1d
idea: 134-01.g1.b1.g1.d1.d1.b1.d1_sharp-fall-shallow-slide
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (78 of 78; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 20-day short return: 0.0798154; t of weighted mean, clustered by day: 2.44573 (threshold: confirm: weighted mean > 0 with t >= 2 and check passes; reject: t <= -2; otherwise inconclusive; fewer than 30 cases: not observable)
- Supporting check: mean excess short return, |forecast| above median minus below median: None, passed: False
- Counts: cases: 60, days: 39, cases above median: 0, cases below median: 6
- Decided by: The main measure meets the confirm rule but the supporting check fails.
- Reading: Situation recomputed from closes inside each window (fall of bar t-2 scaled by the std of 20 daily returns ending at t-2 or at t-3, either accepted; active bars without enough history left out); a case is the first short bet (rise of |forecast| of at least 2 points) in each 20-bar grid cell of its window, weighted by |forecast| at that bar, with its 20-bar return from the signal close inside the window; drift is the coin's mean 20-bar grid return over all its windows; the t clusters cases by UTC day; the supporting check compares unweighted means of cases strictly above vs strictly below the median |forecast|.
- Size: unusual move +7.77 % (t 2.42, the cases of one day together: 39 days) per case over 20 bars, 0.329 of the coin's usual move (23.80 %); normal drift in its direction -1.38 %, total +6.39 %; 60 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.446 (not below 1), 0 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1.d1.d1.b1.d1_sharp-fall-shallow-slide_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1.d1.d1.b1.d1_sharp-fall-shallow-slide_1d`
Measure: `measure.py`
