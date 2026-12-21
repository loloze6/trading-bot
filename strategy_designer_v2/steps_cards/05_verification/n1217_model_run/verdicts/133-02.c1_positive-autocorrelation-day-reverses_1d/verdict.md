---
plan: 133-02.c1_positive-autocorrelation-day-reverses_1d
idea: 133-02.c1_positive-autocorrelation-day-reverses
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: position x (next-day return - coin mean daily return), in-regime bars with nonzero position: -4.84654e-05; t of the mean, cases of one day summed: -0.0873412 (threshold: confirm t >= 2 with supporting difference > 0; reject t <= -2; needs >= 300 cases over >= 100 days)
- Supporting check: signed excess next-day return, top third minus bottom third of |forecast|: 0.00189217, passed: True
- Counts: in-regime cases: 10825, distinct days: 2938
- Decided by: The main measure has -2 < t < 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.087 (below 1), 10825 cases (30 needed).
- Reading: The situation is the 60-pair lag-one autocorrelation of daily close returns recomputed inside each window from the bar's past closes (bars without 61 past returns in the window are judged on the side only), the side is opposite the sign of the fade component's raw value; in-regime means the record's `regime` column is mean_reversion, a case is such a bar with a nonzero postRebalance_current_allocation and a next close in the window, the value is the mean per case with t on per-day sums, and the thirds of |forecast| are the bottom and top n//3 cases pooled over all coins ranked by |forecast|.
- Size: unusual move +0.11 % (t 0.91, the cases of one day together: 2471 days) per case over 1 bars, 0.016 of the coin's usual move (5.47 %); normal drift in its direction +0.00 %, total +0.11 %; 7115 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.087 (below 1), 10825 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/133-02.c1_positive-autocorrelation-day-reverses_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/133-02.c1_positive-autocorrelation-day-reverses_1d`
Measure: `measure.py`
