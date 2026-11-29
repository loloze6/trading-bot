---
plan: 092-01_falling-market-spike-day-two-rise_1d
idea: 092-01_falling-market-spike-day-two-rise
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess day-two return (next-bar return minus coin mean): 0.00400988; t of the mean, cases clustered by day: 0.838994 (threshold: confirm: mean > 0 with t >= 2 over >= 30 cases and correlation > 0; reject: mean < 0 with t <= -2 over >= 30 cases)
- Supporting check: correlation forecast vs excess next-bar return: 0.0389563, passed: True
- Counts: cases: 261, days: 152, active bars: 261
- Decided by: Inconclusive: t between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.839 (below 1), 261 cases (30 needed).
- Reading: The falling profile is the 60-bar close change in percent below -10 (the veto keeps >= -10 as chop), taken from the regime column only on a window's first 60 bars where it cannot be computed; the rise is the recorded big_rise raw value, recomputed from closes where missing; the coin's mean daily return pools all its windows' next-bar returns; the t clusters cases by UTC date with a D/(D-1) correction; the 30-case minimum is applied to the number of cases.
- Size: unusual move +0.41 % (t 0.86, the cases of one day together: 150 days) per case over 1 bars, 0.077 of the coin's usual move (5.47 %); normal drift in its direction +0.08 %, total +0.49 %; 258 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.839 (below 1), 261 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/092-01_falling-market-spike-day-two-rise_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/092-01_falling-market-spike-day-two-rise_1d`
Measure: `measure.py`
