---
plan: 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d2_volatility-graded-weekend-reversal_1d
idea: 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d2_volatility-graded-weekend-reversal
fit: adapted
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean signed excess 2-day return (Sunday close to Tuesday close) over Sunday cases, before costs: 0.00480761; t of the mean: 5.20462 (threshold: confirm: mean > 0 with t >= 2 (and slope t >= 2); reject: mean < 0 with t <= -2)
- Supporting check: slope of signed excess 2-day return on s20/s60 (recomputed from closes): 0.0176308, passed: True
- Counts: Sunday cases: 7833, cases in slope regression: 3910
- Decided by: Main mean positive with t >= 2 and the s20/s60 slope positive with t >= 2.
- Reading: Cases are Sunday (UTC start) bars with nonzero forecast and a close two bars later in the same window, the coin's mean 2-day return is pooled over a 0,2,4,... grid of all its windows, s20/s60 uses within-window daily returns (std ddof 1, cases without 60 returns left out of the regression), and the plan's 300-case minimum is applied as 'not observable'.
- Size: unusual move +0.56 % (t 2.32, the cases of one day together: 542 days) per case over 2 bars, 0.076 of the coin's usual move (7.64 %); normal drift in its direction +0.01 %, total +0.57 %; 6284 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d2_volatility-graded-weekend-reversal_1d.md`
Record: `steps_cards/04_backtest/retest_monday_run/common/backtests/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways.d2_volatility-graded-weekend-reversal_1d`
Measure: `measure.py`
