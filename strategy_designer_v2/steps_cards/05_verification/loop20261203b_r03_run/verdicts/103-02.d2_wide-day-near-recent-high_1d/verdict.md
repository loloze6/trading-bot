---
plan: 103-02.d2_wide-day-near-recent-high_1d
idea: 103-02.d2_wide-day-near-recent-high
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2844 of 2844; 90 % needed).
Evidence:
- Main measure: mean excess 5-bar return, top third minus bottom third of forecast (per coin), regime bars: 0.0216398; Welch t: 1.75819 (threshold: confirm if Welch t >= 2 and supporting check passes; reject if t <= -2; otherwise inconclusive)
- Supporting check: mean excess 5-bar return of top-third cases whose day closed below the prior close: -0.0120876, passed: False
- Counts: cases in top third: 182, cases in bottom third: 190, down-close top-third cases: 58, regime cases: 559
- Decided by: Inconclusive: top-minus-bottom Welch t = 1.76 lies between -2 and 2.
- Reading: Cases are rising-agitated bars at grid positions 0,5,10,... of each window with a full 5-bar return; thirds are split per coin by sorting on forecast (ties by time) into three near-equal groups; 'closed below the prior close' compares with the previous bar of the same window (first bar excluded); the plan's minimum counts, when unmet, give 'not observable' as the workflow requires.
- Size: unusual move -0.96 % (t -1.18, the cases of one day together: 322 days) per case over 5 bars, -0.078 of the coin's usual move (11.22 %); normal drift in its direction +0.56 %, total -0.40 %; 485 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.758 (not below 1), 58 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-02.d2_wide-day-near-recent-high_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-02.d2_wide-day-near-recent-high_1d`
Measure: `measure.py`
