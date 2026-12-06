---
plan: 087-02_agitated-push-off-low-continues_1d
idea: 087-02_agitated-push-off-low-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (235 of 235; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar return of cases over the coin's normal 3-bar drift: 0.0135652; t of the mean, cases clustered by day: 1.49731 (threshold: confirm: mean > 0 with t >= 2 and larger-forecast half beats smaller; reject: mean < 0 with t <= -2)
- Supporting check: mean excess return, larger-forecast half minus smaller half (> 0): -0.0137536, passed: False
- Counts: cases: 153, days: 113
- Decided by: Inconclusive: the t of the mean excess 3-bar return lies between -2 and 2.
- Reading: Situation checked as push_size (recorded last_history_value, recomputed from closes where missing) >= 2 with forecast > 0, regime left to the record; cases are long bets (forecast rise >= 2 from its low since the last bet, from 0 after flat), first per 3-bar cell of each window, not further filtered by regime columns; t clusters deviations by UTC day with a D/(D-1) correction; halves are forecast > median versus forecast <= median; the plan's 30-case/30-day minimum is reported as 'not observable'.
- Size: unusual move +1.36 % (t 1.50, the cases of one day together: 113 days) per case over 3 bars, 0.177 of the coin's usual move (8.25 %); normal drift in its direction +0.32 %, total +1.67 %; 153 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.497 (not below 1), 153 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/087-02_agitated-push-off-low-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/087-02_agitated-push-off-low-continues_1d`
Measure: `measure.py`
