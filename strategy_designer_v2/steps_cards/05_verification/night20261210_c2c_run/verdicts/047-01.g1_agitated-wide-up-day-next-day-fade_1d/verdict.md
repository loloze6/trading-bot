---
plan: 047-01.g1_agitated-wide-up-day-next-day-fade_1d
idea: 047-01.g1_agitated-wide-up-day-next-day-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1298 of 1298; 90 % needed).
Evidence:
- Main measure: drift-adjusted next-day gain of the position (pos x (next return - coin mean daily return)): 0.000469508; t of the mean, cases of one day summed: 0.437816 (threshold: confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2; at least 30 cases)
- Supporting check: mean drift-adjusted next-day return, larger |forecast| half minus smaller half (negative, Welch t <= -1): -0.00376528, passed: True
- Counts: in-regime up-day cases: 1215, days the cases fall on: 525
- Decided by: The main t = 0.44 lies between -2 and 2 on 1215 cases. No effect (common/verdicts.md): t in the idea's direction +0.438 (below 1), 525 cases (30 needed).
- Reading: Up day = close above the prior close inside the same window (a window's first bar, with no prior close, is left out of the situation check and the cases); cases = bars with regime_trend 'falling' and regime_agitation 'agitated', an up day, a nonzero position held after the bar and a next close in the window; the minimum of 30 is applied to these cases; the main t clusters cases by UTC day (deviations summed per day); the supporting split puts |forecast| above the median in the larger half and the rest in the smaller half.
- Size: unusual move +0.09 % (t 0.35, the cases of one day together: 406 days) per case over 1 bars, 0.019 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.02 %; 860 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.438 (below 1), 525 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/047-01.g1_agitated-wide-up-day-next-day-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/047-01.g1_agitated-wide-up-day-next-day-fade_1d`
Measure: `measure.py`
