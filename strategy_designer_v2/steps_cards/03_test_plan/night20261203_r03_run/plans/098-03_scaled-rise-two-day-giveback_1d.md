---
idea: 098-03_scaled-rise-two-day-giveback
brief: 098_rising-calm-strong-close-giveback
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a day's rise, large against the coin's usual daily move over the past 30 days, in a rising calm market -> kept: the day's return over the mean absolute daily return of 30 days, zero on non-rising days; the regime is added by code
- Comparison: the larger the scaled rise, the larger the fall, against ordinary days -> kept: the short position grows with the scaled rise and is zero on ordinary days
- Outcome: the price falls over the next two days -> kept: a 2-bar hold, short only
- Verdict transfer: yes: the forecast measures the idea's scaled rise over its own horizon and side, so a confirm or reject is a verdict on the idea.
Forecast: One component, `MeanAbsScaledReturnComponent` (period 1, window 30): the day's return divided by the mean absolute daily return over the last 30 days. It is standardised over its own past 60 values (min_periods 20), negated, then clipped at 0 from above. The forecast is negative (short) only on up days, and its size grows linearly with the rise in usual daily moves, capped at -20. It is zero on flat and down days. The book holds nothing outside the rising calm regime, which step 3's code adds.
Config: 098-03_scaled-rise-two-day-giveback_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: The sample is the rising calm bars on a non-overlapping 2-bar grid per window. On these bars, regress each coin's 2-day forward return minus its normal 2-day drift (holding, all windows together) on the forecast (post_pipeline_value; 0 on ordinary days). The slope's t has the cases of one day taken together. The idea predicts a positive slope: a more negative forecast is followed by a lower excess return.
- Supporting check: none
- Confirm: The slope is positive with t >= 2.
- Reject: The slope is negative with t <= -2: larger scaled rises are followed by higher excess returns.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a test with fewer than 100 grid bars of nonzero forecast, or with those bars on fewer than 30 distinct days.
