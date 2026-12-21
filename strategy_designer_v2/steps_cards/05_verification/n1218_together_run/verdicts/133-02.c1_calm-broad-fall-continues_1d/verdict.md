---
plan: 133-02.c1_calm-broad-fall-continues_1d
idea: 133-02.c1_calm-broad-fall-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (4268 of 4268; 90 % needed).
Evidence:
- Main measure: mean short-signed 5-bar unusual move (return minus coin drift): 0.00121698; t clustered by day: 0.183338 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: larger |forecast| half minus smaller half, mean short-signed unusual move: 0.0123957, passed: True
- Counts: cases: 813, distinct days: 191
- Decided by: The t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.183 (below 1), 813 cases (30 needed).
- Reading: Situation bars are those where the coin's 3-bar close return (within the window) is below 0 and the share of other coins closing below their close 3 bars earlier exceeds 0.5 (recorded broad_fall_share raw value where present, else recomputed from other_close columns over coins with both closes), with active bars whose situation cannot be computed (first 3 rows of a window) left out of the agreement; cases are grid bars (positions 0,5,10,... of each window) with forecast < 0 and a close 5 bars later in the same window, the drift is the coin's mean 5-bar return over the same grid on all its windows, the day-clustered t sums deviations per UTC day with a G/(G-1) correction, the |forecast| split puts cases above the median in the larger half and the rest in the smaller half, and the plan's 'fewer than 30 cases or 20 days' rule is reported as 'not observable'.
- Size: unusual move +0.44 % (t 0.87, the cases of one day together: 416 days) per case over 5 bars, 0.039 of the coin's usual move (11.90 %); normal drift in its direction -0.49 %, total -0.05 %; 1364 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.183 (below 1), 813 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-02.c1_calm-broad-fall-continues_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-02.c1_calm-broad-fall-continues_1d`
Measure: `measure.py`
