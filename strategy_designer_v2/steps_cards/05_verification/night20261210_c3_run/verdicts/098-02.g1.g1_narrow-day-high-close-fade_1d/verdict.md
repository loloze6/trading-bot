---
plan: 098-02.g1.g1_narrow-day-high-close-fade_1d
idea: 098-02.g1.g1_narrow-day-high-close-fade
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (510 of 510; 90 % needed).
Evidence:
- Main measure: mean unusual 2-bar move in the short direction (minus return less drift): 0.00651788; t of the mean, same-day cases summed: 2.2197 (threshold: t >= 2 confirms (with >= 50 cases on >= 40 days and the supporting check), t <= -2 rejects)
- Supporting check: mean unusual move above-median |forecast| minus below-median: 0.00158381, passed: True
- Counts: cases: 446, days: 312
- Decided by: Confirm rule: t >= 2 with at least 50 cases on at least 40 days, and the supporting check passes.
- Reading: Cases are short bets (a rise of the short forecast of at least 2 points, per the holding-period rule), the first per non-overlapping 2-bar grid cell of each window, measured from the signal close over 2 bars against the coin's mean 2-bar grid return over all its windows; all coins present in the record are used (even those not in the plan's list); the supporting check compares cases strictly above vs strictly below the median |forecast|.
- Size: unusual move +0.65 % (t 2.22, the cases of one day together: 312 days) per case over 2 bars, 0.092 of the coin's usual move (7.25 %); normal drift in its direction -0.32 %, total +0.33 %; 446 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.005149 on the check half (2022 onward) against +0.006518 on every window
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/098-02.g1.g1_narrow-day-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/098-02.g1.g1_narrow-day-high-close-fade_1d`
Measure: `measure.py`
