---
plan: 133-05.g3_outsized-day-then-rise_1d
idea: 133-05.g3_outsized-day-then-rise
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: top third minus bottom third of forecast: mean excess 5-bar return: 0.0141857; Welch t: 3.25649 (threshold: confirm if t >= 2 (top minus bottom), reject if t <= -2, otherwise inconclusive; at least 300 grid cases in each group)
- Supporting check: none
- Counts: grid cases: 5699, top third cases: 1899, bottom third cases: 1899
- Decided by: The top third's excess 5-bar return exceeds the bottom third's with Welch t >= 2.
- Reading: Thirds are formed by ranking all pooled grid cases by forecast (stable tie-break by coin, window, position) and taking the lowest and highest floor(N/3) cases; the coin's mean 5-bar return is the mean over its non-overlapping 5-bar grid returns of all its windows.
- Size: unusual move -0.18 % (t -0.61, the cases of one day together: 1965 days) per case over 5 bars, -0.013 of the coin's usual move (12.14 %); normal drift in its direction +0.79 %, total +0.62 %; 5229 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.005848 on the check half (2022 onward) against +0.01419 on every window
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-05.g3_outsized-day-then-rise_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3_outsized-day-then-rise_1d`
Measure: `measure.py`
