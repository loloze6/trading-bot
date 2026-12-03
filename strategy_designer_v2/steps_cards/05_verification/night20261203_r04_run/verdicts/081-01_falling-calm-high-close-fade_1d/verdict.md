---
plan: 081-01_falling-calm-high-close-fade_1d
idea: 081-01_falling-calm-high-close-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (2900 of 2900; 90 % needed).
Evidence:
- Main measure: mean next-day short-direction excess return over coin drift (day-clustered t): -0.000394204; day-clustered t of the mean: -0.330955 (threshold: confirm: mean > 0 with t >= 2 (and supporting check passes); reject: mean < 0 with t <= -2)
- Supporting check: upper minus lower |forecast| half mean short excess (Welch t > 0): -0.00148011, passed: False
- Counts: distinct days with short cases: 1147, short cases: 2895
- Decided by: Main t between -2 and +2 (or not computable), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.331 (below 1), 1147 cases (30 needed).
- Reading: Situation = raw close_loc > 0 (close above mid-range; prices used where the raw value is not recorded) on a short forecast; the coin's drift is the mean of all its within-window daily returns; the day-clustered t sums each day's deviations with a G/(G-1) correction; the median split puts |forecast| > median in the upper half and <= median in the lower; a day is the UTC date of the bar's timestamp; fewer than 30 distinct days is 'not observable' per the workflow's minimum-count rule.
- Size: unusual move -0.09 % (t -0.65, the cases of one day together: 867 days) per case over 1 bars, -0.020 of the coin's usual move (4.73 %); normal drift in its direction -0.07 %, total -0.16 %; 1978 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.331 (below 1), 1147 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/081-01_falling-calm-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/081-01_falling-calm-high-close-fade_1d`
Measure: `measure.py`
