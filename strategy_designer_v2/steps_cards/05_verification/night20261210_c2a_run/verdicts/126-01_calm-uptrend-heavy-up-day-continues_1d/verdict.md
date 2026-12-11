---
plan: 126-01_calm-uptrend-heavy-up-day-continues_1d
idea: 126-01_calm-uptrend-heavy-up-day-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (581 of 581; 90 % needed).
Evidence:
- Main measure: mean 5-bar excess return of the cases over the coin's mean 5-bar return, before costs: 0.00931672; t of the mean, cases of one day summed: 1.0789 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; else inconclusive)
- Supporting check: upper-half minus lower-half mean excess return (median forecast split): -0.00407733, passed: False
- Counts: cases: 286, distinct days: 238
- Decided by: The t-statistic lies between -2 and 2, which the plan calls inconclusive.
- Reading: A case is the first bet (forecast rise of >= 2 points from its low since the last bet, reset at flat) in each 5-bar grid cell of its window, cases without 5 bars left in the window are dropped, the median split ranks cases by forecast (ties by time) into equal lower and upper halves leaving the middle case out when odd, the day-clustered t uses per-day sums of deviations with a D/(D-1) correction, and situation bars whose prior close or 30-bar volume mean is not in the record are left out of the agreement.
- Size: unusual move +0.93 % (t 1.08, the cases of one day together: 238 days) per case over 5 bars, 0.063 of the coin's usual move (11.73 %); normal drift in its direction +0.75 %, total +1.68 %; 286 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.079 (not below 1), 286 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/126-01_calm-uptrend-heavy-up-day-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/126-01_calm-uptrend-heavy-up-day-continues_1d`
Measure: `measure.py`
