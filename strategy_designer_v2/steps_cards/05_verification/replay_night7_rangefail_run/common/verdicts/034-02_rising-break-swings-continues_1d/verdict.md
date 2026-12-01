---
plan: 034-02_rising-break-swings-continues_1d
idea: 034-02_rising-break-swings-continues
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (2080 of 2080; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 5-bar return of the cases: 0.043835; t of the weighted mean, cases of one day taken together: 4.5021 (threshold: confirm: mean > 0 with t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2)
- Supporting check: Spearman correlation forecast vs excess 5-bar return: 0.0745947, passed: True
- Counts: cases: 753, distinct days: 485
- Decided by: the forecast-weighted mean excess 5-bar return is above 0 with t >= 2 and the Spearman correlation is above 0
- Reading: cases are the forecast's bets (rise of at least 2 points on its side from its lowest level since the last bet), the first bet in each non-overlapping 5-bar cell of each window, with no extra regime filter; weights are the forecast at the bet bar and the day-clustered t sums the weighted deviations per day.
- Size: unusual move +3.16 % (t 4.23, the cases of one day together: 485 days) per case over 5 bars, 0.276 of the coin's usual move (11.93 %); normal drift in its direction +0.76 %, total +3.92 %; 753 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/034-02_rising-break-swings-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/034-02_rising-break-swings-continues_1d`
Measure: `measure.py`
