---
plan: 126-01_calm-uptrend-thin-week-fade_1d
idea: 126-01_calm-uptrend-thin-week-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2314 of 2314; 90 % needed).
Evidence:
- Main measure: position-weighted excess 2-bar return, -(forecast/10) x (r2 - coin mean r2): -0.00191566; t of the mean, cases on the same day summed (day-clustered): -0.669753 (threshold: confirm: day-clustered t >= 2 with correlation < 0; reject: t <= -2; at least 30 distinct case days)
- Supporting check: Pearson correlation of |forecast| with coin excess 2-bar return: -0.00286194, passed: True
- Counts: distinct case days: 528, cases: 1129
- Decided by: The main measure's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction -0.670 (below 1), 528 cases (30 needed).
- Reading: The coin's mean 2-day return is taken on the same non-overlapping 2-bar grid of all its windows, the correlation is Pearson's, the day-clustered standard error uses a G/(G-1) small-sample factor, and the plan's fewer-than-30-case-days rule is reported as not observable as the workflow requires.
- Size: unusual move +0.62 % (t 2.11, the cases of one day together: 399 days) per case over 2 bars, 0.101 of the coin's usual move (7.25 %); normal drift in its direction -0.33 %, total +0.29 %; 548 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.670 (below 1), 528 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/126-01_calm-uptrend-thin-week-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/126-01_calm-uptrend-thin-week-fade_1d`
Measure: `measure.py`
