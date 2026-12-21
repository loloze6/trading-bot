---
plan: 134-01.g1_calm-sharp-fall-recovery-shortfall_1d
idea: 134-01.g1_calm-sharp-fall-recovery-shortfall
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (171 of 171; 90 % needed).
Evidence:
- Main measure: mean short-side excess 10-day return per case: 0.0284059; t of the mean, cases of one day summed: 1.92065 (threshold: confirm: positive with t >= 2 (and rank correlation > 0); reject: negative with t <= -2)
- Supporting check: Spearman rank correlation of forecast size vs short-side excess return: 0.0697022, passed: True
- Counts: independent cases: 131, days with cases: 72
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: The fall is recomputed per window as the 1-day return two bars back over the std (ddof 1) of the 20 daily returns ending on that day, active bars too early in a window to compute it are left out of the agreement; cases are bars where the forecast turns negative from >= 0 (within a window), per coin a case less than 10 days after the previous kept case is dropped, the forecast's size is its absolute value, the day-clustered t uses the per-day sums of deviations with a G/(G-1) correction, and the 30 'independent cases' are the kept cases with a 10-day return.
- Size: unusual move +3.09 % (t 2.09, the cases of one day together: 70 days) per case over 10 bars, 0.207 of the coin's usual move (16.61 %); normal drift in its direction -0.69 %, total +2.40 %; 119 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.921 (not below 1), 72 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1_calm-sharp-fall-recovery-shortfall_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1_calm-sharp-fall-recovery-shortfall_1d`
Measure: `measure.py`
