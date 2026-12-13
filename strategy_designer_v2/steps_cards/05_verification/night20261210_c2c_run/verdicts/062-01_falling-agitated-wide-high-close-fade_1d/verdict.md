---
plan: 062-01_falling-agitated-wide-high-close-fade_1d
idea: 062-01_falling-agitated-wide-high-close-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2544 of 2544; 90 % needed).
Evidence:
- Main measure: mean next-bar excess gain of the short position over the coin's drift: -0.000354572; t of the mean, cases of one day summed: -0.512273 (threshold: confirm: mean > 0 with t >= 2 and the check passing; reject: mean < 0 with t <= -2)
- Supporting check: top-minus-bottom third of the product, next-day return minus coin mean (Welch t <= -1): 0.948162, passed: False
- Counts: distinct days with a short position in the regime: 857, cases: 2514, top third bars: 838, bottom third bars: 838
- Decided by: The t of the mean excess gain lies between -2 and 2 (or could not be computed). No effect (common/verdicts.md): t in the idea's direction -0.512 (below 1), 2514 cases (30 needed).
- Reading: The plan's situation is read as every bar where the raw product (close - low) / 20-day mean range is above 0 (the plan sizes the short continuously by the product, with no cut-off), on the short side; the main measure's mean is the mean over all (coin, bar) cases with its t from the deviations summed per day; thirds are cut by rank over all pooled measured bars; and the plan's 'fewer than 100 distinct days' is applied as a minimum count giving 'not observable'.
- Size: unusual move -0.08 % (t -0.34, the cases of one day together: 489 days) per case over 1 bars, -0.011 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.19 %; 1051 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.512 (below 1), 2514 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/062-01_falling-agitated-wide-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/062-01_falling-agitated-wide-high-close-fade_1d`
Measure: `measure.py`
