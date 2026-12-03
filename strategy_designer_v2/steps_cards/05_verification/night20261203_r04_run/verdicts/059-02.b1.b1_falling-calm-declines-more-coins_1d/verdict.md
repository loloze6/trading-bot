---
plan: 059-02.b1.b1_falling-calm-declines-more-coins_1d
idea: 059-02.b1.b1_falling-calm-declines-more-coins
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (5204 of 5204; 90 % needed).
Evidence:
- Main measure: size-weighted short excess gain over 5 bars, -forecast/10 x (5-bar return - coin mean 5-bar return): -0.000301202; t of the mean, cases summed per day: -0.0438647 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: deepest third: mean 5-bar return minus coin mean < 0: -0.0035064, passed: True
- Counts: distinct grid days with a case: 317, cases: 1002, deepest-third cases: 334
- Decided by: The t lies between -2 and 2 (or does not match the mean's sign), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.044 (below 1), 317 cases (30 needed).
- Reading: Situation check uses raw depth < 0 with forecast < 0 on active bars (regime excluded); the t is the mean of per-day summed deviations over their standard error (days as units) while the reported mean is over cases; the deepest third is the ceil(n/3) most negative forecasts with an unweighted mean excess return; the coin mean is over its 5-bar grid returns of all windows; fewer than 30 grid days is reported as not observable.
- Size: unusual move +0.38 % (t 0.79, the cases of one day together: 468 days) per case over 5 bars, 0.034 of the coin's usual move (11.22 %); normal drift in its direction -0.39 %, total -0.01 %; 893 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.044 (below 1), 317 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/059-02.b1.b1_falling-calm-declines-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/059-02.b1.b1_falling-calm-declines-more-coins_1d`
Measure: `measure.py`
