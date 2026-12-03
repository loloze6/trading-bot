---
plan: 098-01_big-rise-high-close-giveback_1d
idea: 098-01_big-rise-high-close-giveback
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1540 of 1540; 90 % needed).
Evidence:
- Main measure: mean per-case short gain: -(2-bar return - drift) x (-forecast/10), day-clustered t: 0.000263839; t of the mean, cases of one day summed: 0.0643686 (threshold: confirm: t >= 2 and supporting check passes; reject: t <= -2; at least 30 independent cases)
- Supporting check: mean 2-bar return minus drift, top third by -forecast: 0.000689099, passed: False
- Counts: independent cases (days): 425, cases (coin-bars on the 2-bar grid): 733
- Decided by: The main measure's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.064 (below 1), 425 cases (30 needed).
- Reading: Cases are the 2-bar-grid bars with forecast < 0 (the forecast alone selects the rising-calm days); the per-case gain is the short's gain -(return - drift) x (-forecast/10) so a fall scores positive as the reject rule implies; the drift is the coin's mean grid 2-bar return over all its windows; the t sums deviations per UTC day; the 30 independent cases are counted as distinct days; the top third is the floor(n/3) (at least 1) cases with largest -forecast; a minimum count not reached is 'not observable'.
- Size: unusual move +0.24 % (t 0.98, the cases of one day together: 553 days) per case over 2 bars, 0.049 of the coin's usual move (6.69 %); normal drift in its direction -0.28 %, total -0.04 %; 925 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.064 (below 1), 425 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/098-01_big-rise-high-close-giveback_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/098-01_big-rise-high-close-giveback_1d`
Measure: `measure.py`
