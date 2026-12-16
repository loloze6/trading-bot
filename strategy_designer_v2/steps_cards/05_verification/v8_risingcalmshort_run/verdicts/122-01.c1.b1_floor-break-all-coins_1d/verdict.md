---
plan: 122-01.c1.b1_floor-break-all-coins_1d
idea: 122-01.c1.b1_floor-break-all-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (68 of 68; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-side excess 20-bar return (return minus coin's 20-bar drift, signed short): 0.0569631; t of weighted mean, cases summed per day: 1.69655 (threshold: confirm: > 0 with t >= 2 (and bounce > 0); reject: < 0 with t <= -2; otherwise inconclusive)
- Supporting check: mean 2-bar return after cases minus coin's normal 2-bar drift (bounce) > 0: 0.00742505, passed: True
- Counts: cases: 28, distinct days: 25
- Decided by: The t lies between -2 and 2 (or sign and t disagree), which the plan calls inconclusive.
- Reading: Situation computed from prices as close below the minimum low of the 20 prior bars of the same window, active bars lacking 20 prior bars in their window are left out of the agreement; cases are bets (a rise of the short forecast of at least 2 points from its lowest level since the last bet, from 0 after a flat) on break bars with regime_trend 'rising' and regime_agitation 'calm', the first per 20-bar grid cell from each window's first row, with 20 bars ahead in the window; normal drifts are each coin's mean non-overlapping 20- and 2-bar returns over all its windows; the weighted t sums each day's weighted deviations; the bounce is the unweighted mean 2-bar excess return, unsigned.
- Size: unusual move +3.31 % (t 1.34, the cases of one day together: 32 days) per case over 20 bars, 0.119 of the coin's usual move (23.02 %); normal drift in its direction -2.78 %, total +0.54 %; 38 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.697 (not below 1), 28 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/122-01.c1.b1_floor-break-all-coins_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/122-01.c1.b1_floor-break-all-coins_1d`
Measure: `measure.py`
