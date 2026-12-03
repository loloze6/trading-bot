---
plan: 074-01.b1.d1_run-break-fade-widening-swing_1d
idea: 074-01.b1.d1_run-break-fade-widening-swing
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean short-signed next-day return minus coin mean daily return, over forecast<0 bars: 0.00239034; t of the mean, cases grouped by day: 1.61377 (threshold: confirm: mean > 0 with t >= 2 (day-clustered) and check > 0; reject: mean < 0 with t <= -2)
- Supporting check: top-half minus bottom-half |forecast| mean short-signed unusual move: 0.00355372, passed: True
- Counts: cases across the coins: 5779, days with cases: 1262
- Decided by: t between -2 and 2 (or sign/t not meeting either rule): inconclusive.
- Reading: Situation from run_depth raw value > 0 (prices where unrecorded) and 60-bar in-window price return < -10 % (detector's regime where 60 bars are not available); cases with no next bar in the window are left out; top half = the n//2 cases with largest |forecast| (stable sort), bottom half = the rest; the 100-case minimum is applied as 'not observable'.
- Size: unusual move +0.24 % (t 1.61, the cases of one day together: 1261 days) per case over 1 bars, 0.048 of the coin's usual move (5.36 %); normal drift in its direction -0.11 %, total +0.12 %; 5767 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.614 (not below 1), 1262 cases (30 needed)
Plan: `steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d1_run-break-fade-widening-swing_1d.md`
Record: `steps_cards/04_backtest/night9_fallcalmfade_run/common/backtests/074-01.b1.d1_run-break-fade-widening-swing_1d`
Measure: `measure.py`
