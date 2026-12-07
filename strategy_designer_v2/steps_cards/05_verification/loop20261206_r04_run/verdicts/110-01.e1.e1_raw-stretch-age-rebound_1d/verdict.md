---
plan: 110-01.e1.e1_raw-stretch-age-rebound_1d
idea: 110-01.e1.e1_raw-stretch-age-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1902 of 1902; 90 % needed).
Evidence:
- Main measure: slope of excess 5-day return on day count (pooled, day-clustered): 4.0731e-05; slope t, day-clustered SE: 0.229538 (threshold: confirm: slope t >= 2 with supporting check passed; reject: slope t <= -2)
- Supporting check: Welch t of mean excess return, day count > 30 minus day count <= 10: 1.08021, passed: False
- Counts: independent cases: 365, cases with a day count above 30: 142, cases with a day count of 10 or less: 90, days the cases fall on: 156
- Decided by: Inconclusive rule met: the slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.230 (below 1), 90 cases (30 needed).
- Reading: The day count is the stretch_age last_history_value as the plan names it. The coin's mean 5-day return is taken over all its windows' 5-bar grid cells. 'Cases of one day summed as one piece of evidence' is read as a slope standard error clustered by UTC day (CR1). The 'independent cases' are the non-overlapping grid cases. Per the workflow, the plan's minimum counts lead to 'not observable'.
- Size: unusual move -0.54 % (t -0.49, the cases of one day together: 77 days) per case over 5 bars, -0.041 of the coin's usual move (11.37 %); normal drift in its direction +0.66 %, total +0.12 %; 100 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.230 (below 1), 90 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/110-01.e1.e1_raw-stretch-age-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/110-01.e1.e1_raw-stretch-age-rebound_1d`
Measure: `measure.py`
