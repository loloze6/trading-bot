---
plan: 104-03.b1_wide-three-day-rise-continues_1d
idea: 104-03.b1_wide-three-day-rise-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1657 of 1657; 90 % needed).
Evidence:
- Main measure: t of the slope of the excess 5-bar return on the forecast: 1.32834; OLS slope t: 1.32834 (threshold: t >= 2 confirms (with a positive top-minus-bottom-third difference); t <= -2 rejects)
- Supporting check: mean excess 5-bar return, top third minus bottom third of the forecast: 0.00876746, passed: True
- Counts: cases: 344, cases per third: 114
- Decided by: the slope's t is between -2 and 2, which the plan calls inconclusive
- Reading: the situation is close[t] > close[t-3] inside the same window (PriceEvolutionOnPeriod(3) > 0, recomputed from prices because the detector's components are not recorded); active bars without 3 earlier bars in their window are left out of the agreement; the cases are pooled over all coins on each window's own 5-bar grid from its first row; a grid bar whose bar 5 bars later is outside the window is dropped; the coin's mean 5-bar return is taken over all its grid bars of all windows; the slope's t is the OLS slope over its standard error; the thirds are the floor(n/3) cases with the highest and lowest forecast after a stable sort, so ties are broken by record order; fewer than 30 cases is reported as not observable, as the workflow requires
- Size: unusual move -0.35 % (t -0.44, the cases of one day together: 357 days) per case over 5 bars, -0.035 of the coin's usual move (11.55 %); normal drift in its direction +0.80 %, total +0.46 %; 500 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.328 (not below 1), 114 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r06_run/plans/104-03.b1_wide-three-day-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/104-03.b1_wide-three-day-rise-continues_1d`
Measure: `measure.py`
