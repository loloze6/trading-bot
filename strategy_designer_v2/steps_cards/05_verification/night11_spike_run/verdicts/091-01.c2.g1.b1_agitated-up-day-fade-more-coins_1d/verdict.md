---
plan: 091-01.c2.g1.b1_agitated-up-day-fade-more-coins_1d
idea: 091-01.c2.g1.b1_agitated-up-day-fade-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual move of the short over the next day (drift removed): 0.00101629; t, cases on the same day taken together: 0.77833 (threshold: above 0 with t >= 2 to confirm; below 0 with t <= -2 to reject)
- Supporting check: top-fifth minus bottom-fifth mean unusual move by agitation (Welch t 1.323): 0.00348255, passed: True
- Counts: cases: 3296, distinct days: 1172, cases in top fifth: 659, cases in bottom fifth: 659
- Decided by: the main t is between -2 and 2 and no reject rule holds. No effect (common/verdicts.md): t in the idea's direction +0.778 (below 1), 659 cases (30 needed).
- Reading: the falling profile is read as the config's veto, a 60-bar close-to-close change in percent below -10, recomputed inside each window, and active bars without 60 prior bars in their window are left out of the agreement; each fifth is the floor(n/5) cases with the highest or lowest agitation (ties broken by day then coin), and the plan's minimum counts, which it calls inconclusive, give 'not observable' as the workflow requires.
- Size: unusual move +0.09 % (t 0.57, the cases of one day together: 815 days) per case over 1 bars, 0.016 of the coin's usual move (4.85 %); normal drift in its direction -0.09 %, total +0.00 %; 1945 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.778 (below 1), 659 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/091-01.c2.g1.b1_agitated-up-day-fade-more-coins_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-01.c2.g1.b1_agitated-up-day-fade-more-coins_1d`
Measure: `measure.py`
