---
plan: 098-02.g2_light-volume-high-close-fade_1d
idea: 098-02.g2_light-volume-high-close-fade
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (510 of 510; 90 % needed).
Evidence:
- Main measure: mean short-direction 2-bar excess over the coin's mean 2-bar return: 0.00621251; t of the mean, cases of one day summed: 1.83239 (threshold: confirm: mean > 0 with t >= 2 on >= 30 cases and gradient check passes; reject: mean < 0 with t <= -2 on >= 30 cases)
- Supporting check: excess of stronger |forecast| half minus weaker half: 0.00284212, passed: True
- Counts: cases on the grid: 238, days: 172
- Decided by: The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive.
- Reading: Cases are grid bars (positions 0,2,4,... of each window) with forecast < 0 and a close 2 bars later in the same window; the coin's mean 2-bar return is taken on the same non-overlapping grid over all its windows; the t sums the cases' deviations per UTC day (with a D/(D-1) correction); the stronger half is |forecast| strictly above the median, the weaker half at or below it; the 30-case minimum not reached gives 'not observable'.
- Size: unusual move +0.50 % (t 1.73, the cases of one day together: 298 days) per case over 2 bars, 0.096 of the coin's usual move (6.69 %); normal drift in its direction -0.27 %, total +0.23 %; 425 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.832 (not below 1), 238 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/098-02.g2_light-volume-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/098-02.g2_light-volume-high-close-fade_1d`
Measure: `measure.py`
