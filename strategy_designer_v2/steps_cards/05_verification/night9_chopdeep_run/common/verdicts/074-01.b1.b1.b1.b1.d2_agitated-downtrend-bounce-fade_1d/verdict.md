---
plan: 074-01.b1.b1.b1.b1.d2_agitated-downtrend-bounce-fade_1d
idea: 074-01.b1.b1.b1.b1.d2_agitated-downtrend-bounce-fade
fit: adapted
status: confirmed
---
Situation check: 98 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean short-side unusual next-day move (next-day return minus coin's mean daily return, sign flipped): 0.0108468; t of the mean, cases of one day grouped: 2.21596 (threshold: confirm: mean > 0 with t >= 2 (cases of one day grouped); reject: t <= -2)
- Supporting check: mean unusual move of larger-|forecast| half minus smaller half: 0.013398, passed: True
- Counts: cases: 549, distinct days with cases: 231
- Decided by: the mean short-side unusual move is above 0 with t >= 2 and the larger-|forecast| half beats the smaller half.
- Reading: Cases are short bets (forecast moving at least 2 points further short from its lowest short level since the last bet, from 0 after flat or a side change) with the coin's mean taken over all next-day returns of all its windows, the t uses per-day summed deviations with a D/(D-1) correction, the median split puts ties in the smaller half, and the situation check uses the adapted regime's three conditions (the profile veto only narrows it).
- Size: unusual move +1.08 % (t 2.22, the cases of one day together: 231 days) per case over 1 bars, 0.229 of the coin's usual move (4.79 %); normal drift in its direction -0.08 %, total +1.00 %; 549 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night9_chopdeep_run/plans/074-01.b1.b1.b1.b1.d2_agitated-downtrend-bounce-fade_1d.md`
Record: `steps_cards/04_backtest/night9_chopdeep_run/common/backtests/074-01.b1.b1.b1.b1.d2_agitated-downtrend-bounce-fade_1d`
Measure: `measure.py`
