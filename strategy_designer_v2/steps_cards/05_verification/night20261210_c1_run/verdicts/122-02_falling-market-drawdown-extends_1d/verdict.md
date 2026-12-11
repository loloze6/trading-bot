---
plan: 122-02_falling-market-drawdown-extends_1d
idea: 122-02_falling-market-drawdown-extends
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (13515 of 13515; 90 % needed).
Evidence:
- Main measure: t of the slope of 20-day excess return on the forecast, falling-regime grid, days pooled: -0.539526; slope t, clustered by day: -0.539526 (threshold: confirm: slope > 0 with t >= 2 (and supporting check); reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: mean 20-day excess return on grid cases with forecast <= -10: -0.000661497, passed: True
- Counts: grid cases in the falling regime: 642, windows: 27, days: 122, grid cases with forecast at or below -10: 289
- Decided by: |t| < 2: the slope meets neither the confirm nor the reject rule. No effect (common/verdicts.md): t in the idea's direction -0.540 (below 1), 289 cases (30 needed).
- Reading: grid cases are rows 0, 20, 40, ... of each window with a 20-bar forward close inside it, kept when regime_trend is 'falling' and post_pipeline_value is recorded; the coin's mean is the mean of its grid 20-day returns over all windows and regimes; 'pooled by day' is a least-squares slope with standard errors clustered by calendar day; '10 windows' counts distinct window labels across coins; a minimum not reached gives 'not observable'.
- Size: unusual move +0.91 % (t 0.51, the cases of one day together: 291 days) per case over 20 bars, 0.027 of the coin's usual move (26.47 %); normal drift in its direction -3.36 %, total -2.45 %; 520 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.540 (below 1), 289 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c1_run/plans/122-02_falling-market-drawdown-extends_1d.md`
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/122-02_falling-market-drawdown-extends_1d`
Measure: `measure.py`
