---
plan: 134-01.d1_rising-market-shock-next-day-premium_1d
idea: 134-01.d1_rising-market-shock-next-day-premium
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (2688 of 2688; 90 % needed).
Evidence:
- Main measure: mean next-day return minus coin's mean daily return on rising-regime shock days: 0.0055187; t of the mean of per-day summed deviations: 2.16729 (threshold: confirm: mean > 0 with t >= 2 (and slope t >= 2); reject: mean < 0 with t <= -2, or slope t <= -2)
- Supporting check: OLS slope t of excess next-day return on forecast: 0.439182, passed: False
- Counts: distinct days with a shock case: 1374, shock cases: 2669
- Decided by: Main mean confirms (t >= 2) but the slope's t is below 2: inconclusive by the plan.
- Reading: Situation = |r|/s20 >= 1 (from shock_up + shock_down raw values, recomputed from closes inside the window where not recorded) with a long side, regime excluded from that check; shock cases = forecast > 0 and regime_trend == 'rising' with a next close in the same window; the coin's mean daily return is over all its bars in all windows; the reported mean is per case while its t is the one-sample t of the per-day summed deviations; the slope t is from an OLS of per-case excess return on forecast; the 100-day minimum is applied as 'not observable'.
- Size: unusual move +0.71 % (t 2.24, the cases of one day together: 1061 days) per case over 1 bars, 0.112 of the coin's usual move (5.34 %); normal drift in its direction +0.16 %, total +0.88 %; 1822 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.167 (not below 1), 1374 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/134-01.d1_rising-market-shock-next-day-premium_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/134-01.d1_rising-market-shock-next-day-premium_1d`
Measure: `measure.py`
