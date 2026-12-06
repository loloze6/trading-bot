---
plan: 098-02.g2.b1_light-volume-fade-all-coins_1d
idea: 098-02.g2.b1_light-volume-fade-all-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (510 of 510; 90 % needed).
Evidence:
- Main measure: 2-bar forward return after forecast<0 minus after rising-calm forecast-0 bars (non-overlapping grid): -0.00708382; Welch t: -2.16312 (threshold: confirm: difference <= 0 with Welch t <= -2 (and slope > 0); reject: difference >= 0 with Welch t >= +2)
- Supporting check: OLS slope of 2-bar return on forecast among situation cases, > 0: -0.000388045, passed: False
- Counts: situation cases on the grid: 238, distinct days of situation cases: 172, comparison cases (rising calm, forecast 0) on the grid: 1219, active bars: 510
- Decided by: A confirming Welch t <= -2 but the supporting slope is not above 0.
- Reading: Situation = close location (close-low)/(high-low) >= 0.75 from prices and volume ratio < 1 from the recorded light_vol log ratio (rebuilt from prices where not recorded), expected short; the situation group is every grid bar with forecast < 0 (not further filtered by regime), the comparison is grid bars with regime_trend 'rising', regime_agitation 'calm' and forecast 0, and the plan's 'fewer than 30' minimums are applied as not observable.
- Size: unusual move +0.49 % (t 1.72, the cases of one day together: 300 days) per case over 2 bars, 0.096 of the coin's usual move (6.69 %); normal drift in its direction -0.27 %, total +0.22 %; 427 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.163 (not below 1), 172 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/098-02.g2.b1_light-volume-fade-all-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/098-02.g2.b1_light-volume-fade-all-coins_1d`
Measure: `measure.py`
