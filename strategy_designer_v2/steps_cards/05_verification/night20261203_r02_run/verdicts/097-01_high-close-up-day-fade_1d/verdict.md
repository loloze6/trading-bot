---
plan: 097-01_high-close-up-day-fade_1d
idea: 097-01_high-close-up-day-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1312 of 1312; 90 % needed).
Evidence:
- Main measure: mean short-direction 2-bar return minus coin's normal 2-bar drift, per case: 0.00222296; t of the mean, same-day cases pooled: 0.70603 (threshold: confirm: mean > 0 with t >= 2 (and check passes); reject: mean < 0 with t <= -2)
- Supporting check: top-half minus bottom-half |forecast| mean excess return: -0.00117021, passed: False
- Counts: cases: 643, distinct days: 378
- Decided by: The t lies between -2 and 2, meeting neither the confirm nor the reject rule. No effect (common/verdicts.md): t in the idea's direction +0.706 (below 1), 643 cases (30 needed).
- Reading: Situation = close above the prior close with forecast < 0 (first row of each window not judged); normal drift = coin's mean 2-bar return on the non-overlapping grid of all its windows; t = mean / SE with per-day summed deviations (N/(N-1) correction); top half = |forecast| strictly above the median, bottom half = at or below; the plan's 'otherwise inconclusive' for too few cases is reported as 'not observable'.
- Size: unusual move +0.09 % (t 0.31, the cases of one day together: 521 days) per case over 2 bars, 0.016 of the coin's usual move (6.62 %); normal drift in its direction -0.14 %, total -0.04 %; 825 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.706 (below 1), 643 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/097-01_high-close-up-day-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/097-01_high-close-up-day-fade_1d`
Measure: `measure.py`
