---
plan: 066-02_falling-agitated-fortnight-rise-fades_1d
idea: 066-02_falling-agitated-fortnight-rise-fades
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1263 of 1263; 90 % needed).
Evidence:
- Main measure: OLS slope of drift-adjusted 5-bar forward return on |forecast|, regime bars with forecast < 0: -0.000140485; OLS slope t: -0.128982 (threshold: confirm: slope t <= -2 with mean drift-adjusted return < 0; reject: slope t >= +2 or mean drift-adjusted return t >= +2)
- Supporting check: mean drift-adjusted 5-bar return below 0: 0.00424054, passed: False
- Counts: non-overlapping cases: 240, active bars: 1263
- Decided by: Inconclusive: slope t = -0.13 lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction +0.129 (below 1), 240 cases (30 needed).
- Reading: Regime bars are those with regime_trend 'falling' and regime_agitation 'agitated' at grid positions 0,5,10,... of each window, the drift is the coin's mean 5-bar return on that grid over all its windows, the slope t is the ordinary OLS t, and a reject rule met takes precedence over the confirm rule.
- Size: unusual move -1.24 % (t -1.43, the cases of one day together: 170 days) per case over 5 bars, -0.116 of the coin's usual move (11.87 %); normal drift in its direction -0.63 %, total -1.87 %; 265 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.129 (below 1), 240 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/066-02_falling-agitated-fortnight-rise-fades_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/066-02_falling-agitated-fortnight-rise-fades_1d`
Measure: `measure.py`
