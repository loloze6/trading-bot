---
plan: 086-02_rejected-rise-share-fall_1d
idea: 086-02_rejected-rise-share-fall
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2483 of 2483; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-day forward return minus drift on short-forecast size: 0.00135945; OLS slope t: 2.03322 (threshold: confirm: slope < 0 with t <= -2 and supporting mean > 0; reject: slope > 0 with t >= +2)
- Supporting check: mean 3-day excess return in the short direction: -0.0143529, passed: False
- Counts: independent case-days: 278, cases (coin-bars): 809
- Decided by: The slope is positive with t >= +2: larger shares given back are followed by larger rises against the drift. No effect (common/verdicts.md): the plan's reject rule is met.
- Reading: Cases are regime bars (falling and agitated) with forecast < 0 on each window's 3-bar grid from its first row; drift is the coin's mean grid 3-bar return over all its windows; cases on the same UTC day have both their excess returns and their short-forecast sizes (-forecast) summed into one case, and the supporting mean is taken over these day cases; fewer than 30 case-days is reported as not observable.
- Size: unusual move -0.61 % (t -1.30, the cases of one day together: 392 days) per case over 3 bars, -0.076 of the coin's usual move (8.96 %); normal drift in its direction -0.35 %, total -0.97 %; 720 cases
- Effect check (common/verdicts.md): no effect: the plan's reject rule is met
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/086-02_rejected-rise-share-fall_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/086-02_rejected-rise-share-fall_1d`
Measure: `measure.py`
