---
plan: 135-02_choppy-calm-range-widening-falls_1d
idea: 135-02_choppy-calm-range-widening-falls
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1797 of 1797; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-side excess 10-bar return on regime grid bars: -0.0260689; t of the weighted mean, cases of one day pooled: -1.06059 (threshold: confirm: > 0 with t >= 2 and slope check passing; reject: < 0 with t <= -2)
- Supporting check: OLS slope of excess 10-bar return on |forecast| (t <= -1, negative): 1.68721, passed: False
- Counts: independent cases (grid days) with forecast below 0: 89, cases (coin grid bars): 167
- Decided by: The weighted mean's t lies between -2 and 2 (or cannot be computed). No effect (common/verdicts.md): t in the idea's direction -1.061 (below 1), 89 cases (30 needed).
- Reading: Grid of bars 0,10,20,... per window with a full 10-bar return inside the window; regime read as regime_trend=='choppy' and regime_agitation=='calm'; drift is each coin's mean grid 10-bar return over all its windows; the weighted mean's t pools each day's weighted deviations (n/(n-1) correction); the slope check is a plain OLS of unflipped excess return on |forecast|; fewer than 30 grid days is 'not observable'.
- Size: unusual move -1.50 % (t -1.32, the cases of one day together: 166 days) per case over 10 bars, -0.088 of the coin's usual move (16.70 %); normal drift in its direction -0.84 %, total -2.34 %; 204 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.061 (below 1), 89 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/135-02_choppy-calm-range-widening-falls_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/135-02_choppy-calm-range-widening-falls_1d`
Measure: `measure.py`
