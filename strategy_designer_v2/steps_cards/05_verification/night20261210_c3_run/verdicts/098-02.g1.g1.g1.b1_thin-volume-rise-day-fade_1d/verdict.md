---
plan: 098-02.g1.g1.g1.b1_thin-volume-rise-day-fade_1d
idea: 098-02.g1.g1.g1.b1_thin-volume-rise-day-fade
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1078 of 1078; 90 % needed).
Evidence:
- Main measure: mean short-direction 2-day excess return over coin mean, per case day: 0.0139672; t of the mean over case days: 2.50434 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 30 case days)
- Supporting check: slope of short excess 2-day return on |forecast|: 0.000494781, passed: True
- Counts: independent case days: 308, cases: 510
- Decided by: Mean short-direction excess 2-day return above 0 with t >= 2 and a positive slope on forecast size.
- Reading: Detector components rebuilt from prices inside each window (day return, close location (close-low)/(high-low), volume over the mean of the 20 prior bars), active bars whose values cannot be computed (window start) left out of the agreement; cases are grid bars with forecast < 0, the coin mean is over all its grid 2-bar returns, the slope is the least-squares slope of per-case excess on |forecast|, and the plan's 30 case days minimum is treated as a minimum count (not observable).
- Size: unusual move +0.84 % (t 2.80, the cases of one day together: 451 days) per case over 2 bars, 0.129 of the coin's usual move (7.25 %); normal drift in its direction -0.33 %, total +0.51 %; 758 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.009892 on the check half (2022 onward) against +0.01397 on every window
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/098-02.g1.g1.g1.b1_thin-volume-rise-day-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/098-02.g1.g1.g1.b1_thin-volume-rise-day-fade_1d`
Measure: `measure.py`
