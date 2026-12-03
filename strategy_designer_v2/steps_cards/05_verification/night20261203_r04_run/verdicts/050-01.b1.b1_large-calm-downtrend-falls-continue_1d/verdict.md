---
plan: 050-01.b1.b1_large-calm-downtrend-falls-continue_1d
idea: 050-01.b1.b1_large-calm-downtrend-falls-continue
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (935 of 935; 90 % needed).
Evidence:
- Main measure: mean excess short 5-bar return of the short bets (coin return minus its normal 5-bar drift, negated): 0.0130864; t of the mean, cases of each day taken together: 1.48585 (threshold: confirm: mean > 0 with day-clustered t >= 2 and check > 0; reject: mean < 0 with t <= -2)
- Supporting check: mean excess short return, larger half of |forecast| minus smaller half: 0.0182096, passed: True
- Counts: independent case-days: 187, cases: 282
- Decided by: The t lies between -2 and 2.
- Reading: Situation checked as the raw wk_fall value <= -1 with a negative forecast (the regime is left to the regime columns); a case is the first short bet (forecast falling at least 2 points below its least-negative level since the last short bet, reset at flat or long) in each 5-bar grid cell of a window, its return taken from that bet's close to 5 bars later inside the window; the coin's drift is the mean of its non-overlapping 5-bar returns on the grid of all its windows; the t clusters cases by UTC date with a G/(G-1) correction; the check splits cases into absolute forecast above the median versus at or below it.
- Size: unusual move +1.31 % (t 1.49, the cases of one day together: 187 days) per case over 5 bars, 0.124 of the coin's usual move (11.22 %); normal drift in its direction -0.34 %, total +0.97 %; 282 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.486 (not below 1), 187 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/050-01.b1.b1_large-calm-downtrend-falls-continue_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/050-01.b1.b1_large-calm-downtrend-falls-continue_1d`
Measure: `measure.py`
