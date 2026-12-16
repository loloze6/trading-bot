---
plan: 133-02.b1_down-volume-skew-more-coins_1d
idea: 133-02.b1_down-volume-skew-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1541 of 1541; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x 3-bar excess return (short cases, rising calm): 0.00420396; t of the mean, cases clustered by day: 1.31478 (threshold: confirm: positive with t >= 2 and supporting check passes; reject: negative with t <= -2)
- Supporting check: mean excess return, larger-|forecast| half minus smaller half, below 0: -0.00689124, passed: True
- Counts: cases: 504, distinct days: 313
- Decided by: The t lies between -2 and 2.
- Reading: Situation = raw log down/up volume skew > 0 with forecast < 0 (regime excluded); t clusters cases by UTC day (per-day summed deviations, m/(m-1) correction) around the mean over cases; the larger-short half is |forecast| strictly above the median, the smaller half at or below it; the coin's mean 3-bar return is over the non-overlapping grid of all its windows; a missing minimum count gives 'not observable'.
- Size: unusual move +0.52 % (t 1.76, the cases of one day together: 345 days) per case over 3 bars, 0.070 of the coin's usual move (8.91 %); normal drift in its direction -0.43 %, total +0.09 %; 427 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.315 (not below 1), 504 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/133-02.b1_down-volume-skew-more-coins_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/133-02.b1_down-volume-skew-more-coins_1d`
Measure: `measure.py`
