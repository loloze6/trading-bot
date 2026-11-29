---
plan: 091-01.c2_modest-rise-next-day-fade_1d
idea: 091-01.c2_modest-rise-next-day-fade
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean next-day return minus coin's mean daily return, short side, on forecast<0 bars: 0.0018975; t of the mean, cases pooled per day: 1.47832 (threshold: mean > 0 with day-pooled t >= 2 to confirm; mean < 0 with t <= -2 to reject)
- Supporting check: Welch t of next-day return, larger-|forecast| half minus smaller-|forecast| half: -2.47708, passed: True
- Counts: cases: 5398, distinct days: 1500
- Decided by: Neither the confirm nor the reject rule is met (inconclusive rule).
- Reading: Falling profile taken as the 60-bar price change in percent below -10 (regime 'trending' used where 60 bars are not inside the window), the day-pooled t sums the cases' deviations per UTC day, the halves are the top and bottom floor(n/2) cases by |forecast| (middle case dropped if odd), and the minimum is unmet if either 100 cases or 60 distinct days is not reached.
- Size: unusual move +0.27 % (t 1.93, the cases of one day together: 1325 days) per case over 1 bars, 0.050 of the coin's usual move (5.47 %); normal drift in its direction -0.08 %, total +0.19 %; 3883 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.478 (not below 1), 5398 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/091-01.c2_modest-rise-next-day-fade_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-01.c2_modest-rise-next-day-fade_1d`
Measure: `measure.py`
