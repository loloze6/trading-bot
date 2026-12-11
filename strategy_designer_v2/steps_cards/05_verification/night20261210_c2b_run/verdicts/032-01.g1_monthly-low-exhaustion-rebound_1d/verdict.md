---
plan: 032-01.g1_monthly-low-exhaustion-rebound_1d
idea: 032-01.g1_monthly-low-exhaustion-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (243 of 243; 90 % needed).
Evidence:
- Main measure: 3-day forward return, falling-agitated signal bars (forecast>0) minus other falling-agitated bars, before costs: 0.00453453; Welch t: 0.413318 (threshold: difference > 0 with Welch t >= 2 (and slope > 0) confirms; difference < 0 with Welch t <= -2 rejects)
- Supporting check: OLS slope of 3-day forward return on forecast among signal cases: 0.00419206, passed: True
- Counts: non-overlapping signal cases: 65, non-overlapping other falling-agitated cases: 845, active bars: 243
- Decided by: Welch t lies between -2 and 2 (or its sign disagrees with the difference), meeting neither confirm nor reject. No effect (common/verdicts.md): t in the idea's direction +0.413 (below 1), 65 cases (30 needed).
- Reading: Situation check uses the recorded low30_depth raw value (recomputed in-window from closes where not recorded) and counts an active bar as agreeing when that value is below 0 and the forecast is positive; signal cases are grid bars in the falling-agitated regime with forecast > 0, others are the remaining falling-agitated grid bars, and the plan's 'fewer than 30 signal cases' minimum is applied as not observable.
- Size: unusual move +1.46 % (t 1.32, the cases of one day together: 62 days) per case over 3 bars, 0.177 of the coin's usual move (8.71 %); normal drift in its direction +0.06 %, total +1.52 %; 97 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.413 (below 1), 65 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/032-01.g1_monthly-low-exhaustion-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/032-01.g1_monthly-low-exhaustion-rebound_1d`
Measure: `measure.py`
