---
plan: 098-02.g1.g1.g1.b1.g1_thin-volume-high-close-fade_1d
idea: 098-02.g1.g1.g1.b1.g1_thin-volume-high-close-fade
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1342 of 1342; 90 % needed).
Evidence:
- Main measure: mean signed excess 2-bar fall after short bets (minus coin's mean 2-bar return): 0.00753378; t of the mean, cases of one day taken together: 2.83031 (threshold: confirm: mean > 0 with day-clustered t >= 2 and check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean signed excess fall, lighter-volume half (|forecast| above median) minus heavier half: 0.000343413, passed: True
- Counts: distinct case days: 534, cases: 854, lighter-half cases: 427, heavier-half cases: 427
- Decided by: Main mean above 0 with t >= 2 and the lighter-volume half falls more than the heavier half.
- Reading: A grid cell with several bets is read at its first bet bar (return from that bar's close, dropped if t+2 leaves the window), the coin's mean 2-bar return is over non-overlapping grid returns of all its windows, and the lighter half is cases with |forecast| strictly above the median, the heavier half the rest.
- Size: unusual move +0.75 % (t 2.83, the cases of one day together: 534 days) per case over 2 bars, 0.112 of the coin's usual move (7.25 %); normal drift in its direction -0.33 %, total +0.42 %; 854 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.007541 on the check half (2022 onward) against +0.007534 on every window
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/098-02.g1.g1.g1.b1.g1_thin-volume-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/098-02.g1.g1.g1.b1.g1_thin-volume-high-close-fade_1d`
Measure: `measure.py`
