---
plan: 060-02.d1.d2.d1_volume-signal-in-deeper-falls_1d
idea: 060-02.d1.d2.d1_volume-signal-in-deeper-falls
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: |forecast|-weighted mean signed 5-day excess return: 0.00630928; t of the weighted mean, cases of one day summed: 1.30842 (threshold: confirm if > 0 with t >= 2; reject if < 0 with t <= -2; at least 30 independent days)
- Supporting check: none
- Counts: independent days: 338, cases: 2133
- Decided by: Inconclusive: the t lies between -2 and 2 with at least 30 independent days.
- Reading: The 20-day return is computed from closes inside the window when 20 prior bars exist (else the recorded regime 'trending' is taken), the expected side is the sign of ln(30-day mean volume / prior 30-day mean) from volumes when 60 bars exist (else the sign of the raw volfall value); the coin's mean 5-day return is over the non-overlapping grid of all its windows, the t is a ratio-estimator t with weighted deviations summed per UTC day, and fewer than 30 independent days is reported as 'not observable'.
- Size: unusual move +0.53 % (t 1.69, the cases of one day together: 866 days) per case over 5 bars, 0.047 of the coin's usual move (12.26 %); normal drift in its direction -0.11 %, total +0.42 %; 2070 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.308 (not below 1), 2133 cases (30 needed)
Plan: `steps_cards/03_test_plan/night8_fallingcalm_run/plans/060-02.d1.d2.d1_volume-signal-in-deeper-falls_1d.md`
Record: `steps_cards/04_backtest/night8_fallingcalm_run/common/backtests/060-02.d1.d2.d1_volume-signal-in-deeper-falls_1d`
Measure: `measure.py`
