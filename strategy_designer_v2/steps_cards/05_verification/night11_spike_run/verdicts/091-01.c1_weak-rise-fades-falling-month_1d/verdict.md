---
plan: 091-01.c1_weak-rise-fades-falling-month_1d
idea: 091-01.c1_weak-rise-fades-falling-month
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of (-forecast/10) x excess 3-bar return over holding the coin: -0.00399586; t of the mean, cases of one day taken together: -1.2078 (threshold: confirm above 0 with t >= 2; reject below 0 with t <= -2)
- Supporting check: mean excess 3-bar return, larger |forecast| half minus smaller half (below 0): -5.69959e-05, passed: True
- Counts: grid cases: 2435, distinct days: 631
- Decided by: neither the confirm nor the reject rule is met (main t between -2 and 2, or the check fails without Welch t >= 2) No effect (common/verdicts.md): t in the idea's direction -1.208 (below 1), 2435 cases (30 needed).
- Reading: the situation is rebuilt from closes inside each window (30-day return close[t]/close[t-30]-1 < 0 and one-day return > 0, short side), active bars without 30 prior bars in their window are left out; the coin's mean 3-bar return is taken on the same non-overlapping grid of all its windows, the day-clustered t uses deviations summed per UTC day with a G/(G-1) correction, and the median split puts |forecast| above the median in the larger half and the rest in the smaller half
- Size: unusual move +0.60 % (t 2.52, the cases of one day together: 1410 days) per case over 3 bars, 0.060 of the coin's usual move (9.13 %); normal drift in its direction -0.28 %, total +0.32 %; 4196 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.208 (below 1), 2435 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/091-01.c1_weak-rise-fades-falling-month_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-01.c1_weak-rise-fades-falling-month_1d`
Measure: `measure.py`
