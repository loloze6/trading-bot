---
plan: 135-01.d2_heavy-falls-rebound-in-declines_1h
idea: 135-01.d2_heavy-falls-rebound-in-declines
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (25995 of 25995; 90 % needed).
Evidence:
- Main measure: slope of next 48-bar excess return on forecast (grid, regime, forecast>0): 0.00233262; OLS slope t, day-clustered: 2.64069 (threshold: slope t >= 2 with supporting check passing and >= 100 cases confirms; slope t <= -2 rejects)
- Supporting check: forecast-weighted mean of next 48-bar excess return: 0.0238784, passed: True
- Counts: grid cases with a positive forecast inside the regime: 557, days the cases fall on: 267
- Decided by: Confirm rule: slope t >= 2 and the weighted mean excess return is above 0 with t >= 2, over at least 100 cases.
- Reading: Situation bars are those where the component's raw value (else the 24-bar close return) is below 0, with a positive forecast as the long side; the regime is regime_trend == 'falling' and regime_agitation == 'agitated' on the grid bar; holding is the coin's mean next-48-bar return over all its windows' grid bars; both t's use day-clustered errors (per-UTC-day sums of the cases' deviations, with a G/(G-1) correction); fewer than 100 cases is reported as not observable.
- Size: unusual move +0.61 % (t 1.50, the cases of one day together: 432 days) per case over 48 bars, 0.078 of the coin's usual move (7.27 %); normal drift in its direction +0.19 %, total +0.80 %; 961 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.002498 on the check half (2022 onward) against +0.002333 on every window
Plan: `steps_cards/03_test_plan/n1217_volume_run/plans/135-01.d2_heavy-falls-rebound-in-declines_1h.md`
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/135-01.d2_heavy-falls-rebound-in-declines_1h`
Measure: `measure.py`
