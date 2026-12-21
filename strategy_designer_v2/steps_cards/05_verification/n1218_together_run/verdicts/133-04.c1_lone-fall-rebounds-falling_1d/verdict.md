---
plan: 133-04.c1_lone-fall-rebounds-falling_1d
idea: 133-04.c1_lone-fall-rebounds-falling
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (1121 of 1121; 90 % needed).
Evidence:
- Main measure: mean excess 5-day return after forecast > 0 (vs holding), before costs: -0.00109974; t of the mean, cases of one day summed: -0.110021 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess 5-day return on forecast > 0: -0.00417591, passed: False
- Counts: cases: 217, distinct days: 118
- Decided by: The t of the mean excess 5-day return lies between -2 and 2 (neither confirm nor reject). No effect (common/verdicts.md): t in the idea's direction -0.110 (below 1), 217 cases (30 needed).
- Reading: Cases are grid bars (positions 0,5,10,... of each window) with forecast > 0 and a close 5 bars later in the same window, holding is the coin's mean non-overlapping 5-bar return over all its windows, the day-clustered t uses per-day summed deviations with a D/(D-1) correction, the other coins' down share is over those with a valid 3-day return (recorded raw values fill the first 3 bars of a window), and the plan's 30-case/30-day minimum is reported as 'not observable'.
- Size: unusual move +0.36 % (t 0.60, the cases of one day together: 397 days) per case over 5 bars, 0.038 of the coin's usual move (12.20 %); normal drift in its direction +0.62 %, total +0.99 %; 640 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.110 (below 1), 217 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-04.c1_lone-fall-rebounds-falling_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-04.c1_lone-fall-rebounds-falling_1d`
Measure: `measure.py`
