---
plan: 091-01.c2.b1_modest-rise-fade-more-coins_1d
idea: 091-01.c2.b1_modest-rise-fade-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean signed excess next-day return (short): 0.0018975; t, cases of one day summed: 1.47832 (threshold: above 0 with t >= 2 (and supporting check) to confirm; below 0 with t <= -2 to reject)
- Supporting check: mean signed excess return, top half of |forecast| minus bottom half: 0.00335406, passed: True
- Counts: cases: 5398, distinct days: 1500
- Decided by: The t is between -2 and 2, which the plan calls inconclusive.
- Reading: The falling profile is recomputed as the 60-bar close-to-close change below -10 % and the up day as close above the prior close inside each window, falling back on the recorded regime (mean_reversion) on bars where the prices of the window cannot give them; the coin's mean daily return is the mean of all its 1-bar returns over all its windows; the day-clustered t sums the deviations of the cases per UTC day (with a D/(D-1) correction); the top half of |forecast| is the upper floor(n/2) cases by |forecast|, ties kept in record order.
- Size: unusual move +0.27 % (t 1.93, the cases of one day together: 1325 days) per case over 1 bars, 0.050 of the coin's usual move (5.47 %); normal drift in its direction -0.08 %, total +0.19 %; 3883 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.478 (not below 1), 5398 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/091-01.c2.b1_modest-rise-fade-more-coins_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-01.c2.b1_modest-rise-fade-more-coins_1d`
Measure: `measure.py`
