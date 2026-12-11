---
plan: 098-02.g1.g1.g1.b1.g1.g1_thin-top-close-two-day-fade_1d
idea: 098-02.g1.g1.g1.b1.g1.g1_thin-top-close-two-day-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (248 of 248; 90 % needed).
Evidence:
- Main measure: mean short-direction unusual 2-bar move over the cases, t by day: 0.00380118; t of the mean, cases clustered by day: 0.815626 (threshold: confirm: mean > 0 with t >= 2 and supporting check passing; reject: mean < 0 with t <= -2; at least 30 days carrying cases)
- Supporting check: stronger half (|forecast| > median) mean unusual move minus weaker half's: 0.0173548, passed: True
- Counts: days carrying cases: 166, cases: 217
- Decided by: The t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.816 (below 1), 166 cases (30 needed).
- Reading: Situation checked from recorded close_top and light_vol raw values (prices where missing) without the regime; a case is the first short bet (rise of -forecast by >= 2 from its lowest short level since the last bet, reset on flat/long) in each 2-bar grid cell from the window's first row; stronger half is |forecast| strictly above the median, weaker half the rest; fewer than 30 case days gives 'not observable'.
- Size: unusual move +0.38 % (t 0.82, the cases of one day together: 166 days) per case over 2 bars, 0.061 of the coin's usual move (7.25 %); normal drift in its direction -0.30 %, total +0.08 %; 217 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.816 (below 1), 166 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/098-02.g1.g1.g1.b1.g1.g1_thin-top-close-two-day-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/098-02.g1.g1.g1.b1.g1.g1_thin-top-close-two-day-fade_1d`
Measure: `measure.py`
