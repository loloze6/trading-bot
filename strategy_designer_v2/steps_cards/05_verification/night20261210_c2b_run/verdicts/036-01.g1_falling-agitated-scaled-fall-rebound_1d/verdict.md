---
plan: 036-01.g1_falling-agitated-scaled-fall-rebound_1d
idea: 036-01.g1_falling-agitated-scaled-fall-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1396 of 1396; 90 % needed).
Evidence:
- Main measure: OLS slope of the coin-demeaned 3-bar return on the forecast, on grid bars with forecast > 0: 0.000937569; OLS slope t: 1.39646 (threshold: confirm: slope t >= 2 and mean excess 3-bar return > 0; reject: slope t <= -2)
- Supporting check: mean excess 3-bar return on case bars > 0: 0.00751712, passed: True
- Counts: independent grid cases with a forecast above 0: 410
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule).
- Reading: Cases are the bars at positions 0, 3, 6, ... of each window with forecast > 0 and a close 3 bars later in the same window, the coin's mean 3-bar return is taken on that same grid over all its windows, the slope's t is the ordinary OLS t of scipy linregress, and the plan's 'fewer than 30 cases' rule is applied as a minimum count (not observable).
- Size: unusual move +0.43 % (t 0.86, the cases of one day together: 374 days) per case over 3 bars, 0.051 of the coin's usual move (8.71 %); normal drift in its direction +0.23 %, total +0.66 %; 718 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.396 (not below 1), 410 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/036-01.g1_falling-agitated-scaled-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/036-01.g1_falling-agitated-scaled-fall-rebound_1d`
Measure: `measure.py`
