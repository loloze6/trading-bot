---
plan: 134-01.g1.b1.g1.d1.d1.b1_sharper-fall-more-coins_1d
idea: 134-01.g1.b1.g1.d1.d1.b1_sharper-fall-more-coins
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (78 of 78; 90 % needed).
Evidence:
- Main measure: mean unusual 20-bar move in the short's direction (return minus normal drift), before costs: 0.0777388; t of the mean, same-day cases grouped: 2.38613 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of unusual move on |forecast|: 0.0137736, passed: True
- Counts: cases: 60, cases on distinct days: 39
- Decided by: The mean unusual move in the short's direction is positive with t >= 2 and the slope is above 0.
- Reading: Cases are bets (a rise of the short forecast of at least 2 points from its lowest level since the last bet), the first per 20-bar grid cell of each window, with a full 20-bar return inside the window; the normal drift is the coin's mean non-overlapping 20-bar return over all its windows; the t sums deviations per UTC day with a G/(G-1) correction; the 30-case minimum counts distinct days and, below it, the status is 'not observable'; active bars whose situation cannot be computed inside the window (first two bars) are left out of the agreement.
- Size: unusual move +7.77 % (t 2.42, the cases of one day together: 39 days) per case over 20 bars, 0.329 of the coin's usual move (23.80 %); normal drift in its direction -1.38 %, total +6.39 %; 60 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (28 cases, 28 days)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1.d1.d1.b1_sharper-fall-more-coins_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1.d1.d1.b1_sharper-fall-more-coins_1d`
Measure: `measure.py`
