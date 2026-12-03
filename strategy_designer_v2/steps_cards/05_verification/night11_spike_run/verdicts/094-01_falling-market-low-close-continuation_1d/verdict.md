---
plan: 094-01_falling-market-low-close-continuation_1d
idea: 094-01_falling-market-low-close-continuation
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 3-bar short-direction unusual move (return minus coin's normal 3-day drift): 0.00124594; t of the mean, cases pooled by day: 0.452962 (threshold: mean > 0 with t >= 2 confirms (with supporting check); t <= -2 rejects)
- Supporting check: deep (low_close >= 0.75) minus shallow mean unusual move: -0.001331, passed: False
- Counts: independent case-days: 1107, cases: 3225, deep cases: 1950, shallow cases: 1275, active bars: 5366
- Decided by: The t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.453 (below 1), 1107 cases (30 needed).
- Reading: Cases are the strategy's short bets (forecast rising on the short side by at least 2 points from its lowest level since the last bet), the first bet in each non-overlapping 3-bar grid cell of a window, measured from that bet's close; the t clusters cases by calendar day; the falling profile is recomputed as the 60-bar close change in percent below -10 (and down day / location from prices), falling back to the recorded regime where the window's own history is too short; the plan's 30 case-day minimum, if missed, gives 'not observable'.
- Size: unusual move +0.12 % (t 0.45, the cases of one day together: 1107 days) per case over 3 bars, 0.007 of the coin's usual move (9.13 %); normal drift in its direction -0.26 %, total -0.14 %; 3225 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.453 (below 1), 1107 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/094-01_falling-market-low-close-continuation_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/094-01_falling-market-low-close-continuation_1d`
Measure: `measure.py`
