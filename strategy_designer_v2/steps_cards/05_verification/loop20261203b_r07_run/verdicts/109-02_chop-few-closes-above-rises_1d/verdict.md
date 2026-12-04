---
plan: 109-02_chop-few-closes-above-rises_1d
idea: 109-02_chop-few-closes-above-rises
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1769 of 1769; 90 % needed).
Evidence:
- Main measure: t of OLS slope of excess 5-bar forward return on forecast (regime bars, non-overlapping grid): 0.278183; OLS slope t: 0.278183 (threshold: confirm t >= 2; reject t <= -2; otherwise inconclusive; at least 100 independent 5-bar cases in regime)
- Supporting check: none
- Counts: independent 5-bar cases inside the regime, all coins: 384
- Decided by: Slope t = 0.28 lies between -2 and 2, the plan's inconclusive rule. No effect (common/verdicts.md): t in the idea's direction +0.278 (below 1), 384 cases (30 needed).
- Reading: Situation taken as a positive share of prior 30 closes at or below the close with a long forecast; cases are grid bars (positions 0,5,10,... per window) with regime_trend choppy and regime_agitation agitated and a non-missing forecast (zeros included), pooled over coins in one OLS with the coin's mean grid 5-bar return removed; the plan's 'fewer than 100 cases' rule is applied as a minimum count (not observable).
- Size: unusual move +0.21 % (t 0.31, the cases of one day together: 227 days) per case over 5 bars, 0.019 of the coin's usual move (11.22 %); normal drift in its direction +0.93 %, total +1.15 %; 287 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.278 (below 1), 384 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/109-02_chop-few-closes-above-rises_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/109-02_chop-few-closes-above-rises_1d`
Measure: `measure.py`
