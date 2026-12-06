---
plan: 032-01.b1_monthly-low-exhaustion-rebound_1d
idea: 032-01.b1_monthly-low-exhaustion-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (209 of 209; 90 % needed).
Evidence:
- Main measure: mean excess 7-bar return of the bets in the regime (over the coin's mean 7-bar return): 0.0208202; t of the mean, cases summed per day: 1.04576 (threshold: confirm: t >= 2 and slope > 0 with >= 30 cases; reject: t <= -2 with >= 30 cases)
- Supporting check: slope of excess 7-bar return on the signal-bar forecast: -0.000129285, passed: False
- Counts: cases: 62, distinct days: 46
- Decided by: t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Bets are long forecast rises of >= 2 points from the lowest level since the last bet (from 0 after a flat), only on bars with regime_trend 'falling' and regime_agitation 'agitated', the first such bet per 7-bar cell (cells counted from each window's first row) kept and dropped if its 7-bar return leaves the window; the coin's drift is its mean 7-bar grid return over all its windows; t is clustered by signal day (deviations summed per day, K/(K-1) correction); the minimums read as at least 30 cases and at least 20 distinct days, either missing giving 'not observable'.
- Size: unusual move +2.08 % (t 1.06, the cases of one day together: 46 days) per case over 7 bars, 0.142 of the coin's usual move (13.11 %); normal drift in its direction +0.37 %, total +2.45 %; 62 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.046 (not below 1), 62 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/032-01.b1_monthly-low-exhaustion-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/032-01.b1_monthly-low-exhaustion-rebound_1d`
Measure: `measure.py`
