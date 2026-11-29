---
plan: 020-01_resistance-retest-turns-down.d2_thirty-day-momentum-continues_1d
idea: 020-01_resistance-retest-turns-down.d2_thirty-day-momentum-continues
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of de-drifted 5-bar forward return on the forecast (pooled, non-overlapping grid): 0.000548923; OLS t of the slope: 4.91241 (threshold: t >= 2 confirms (with timing gain > 0); t <= -2 rejects; at least 300 grid cases)
- Supporting check: book's mean daily return before costs minus its gain from the market's rise: 0.00114357, passed: True
- Counts: non-overlapping grid cases with a recorded forecast: 10848
- Decided by: Confirm: the slope's t is 2 or more and the book's timing gain is above 0.
- Reading: Grid bars are positions 0,5,10,... of each window with a full 5-bar return inside it, the drift is each coin's mean grid return over all its windows, zero forecasts count as recorded, and the book is position x next-bar return averaged over coins per day with fewer than 300 cases treated as not observable.
- Size: unusual move +0.72 % (t 2.60, the cases of one day together: 2275 days) per case over 5 bars, 0.049 of the coin's usual move (12.26 %); normal drift in its direction -0.02 %, total +0.70 %; 7753 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night3_levels_run/plans/020-01_resistance-retest-turns-down.d2_thirty-day-momentum-continues_1d.md`
Record: `steps_cards/04_backtest/night3_levels_run/common/backtests/020-01_resistance-retest-turns-down.d2_thirty-day-momentum-continues_1d`
Measure: `measure.py`
