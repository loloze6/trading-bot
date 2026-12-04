---
plan: 107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range_1d
idea: 107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1369 of 1369; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 10-bar forward return on forecast, rising calm grid bars: 0.00135781; OLS slope t: 1.03178 (threshold: slope t >= 2 confirms (with check); slope t <= -2 rejects; otherwise inconclusive)
- Supporting check: Welch t of excess 10-bar return, forecast > 0 minus forecast == 0, > 0: -0.0536892, passed: False
- Counts: grid cases in the regime: 248, grid cases at a forecast above 0: 131, grid cases at a forecast of 0: 117
- Decided by: Slope t is between -2 and 2, which the plan calls inconclusive.
- Reading: Coin mean 10-bar return taken over the same non-overlapping grid of all its windows (all regimes); grid cases in the regime are grid bars whose regime_trend is 'rising' and regime_agitation 'calm' with a full 10-bar forward return in the window; the plan's minimum counts, which it calls inconclusive when unmet, are reported as 'not observable' as the workflow requires.
- Size: unusual move -1.94 % (t -1.77, the cases of one day together: 172 days) per case over 10 bars, -0.149 of the coin's usual move (15.20 %); normal drift in its direction +1.44 %, total -0.50 %; 234 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.032 (not below 1), 117 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r08_run/plans/107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r08_run/backtests/107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range_1d`
Measure: `measure.py`
