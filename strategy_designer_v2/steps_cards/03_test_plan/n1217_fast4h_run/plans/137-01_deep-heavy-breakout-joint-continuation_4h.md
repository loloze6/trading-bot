---
idea: 137-01_deep-heavy-breakout-joint-continuation
brief: 137_deep-heavy-day-high-breakout-continues
data-instruments: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 1a0820ac9efd
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a 4h bar closes above the highest price of the previous 24 hours -> kept: the component is 0 unless the close clears the prior 6 bars' high, which excludes the current bar.
- Comparison: the clearance measured against the mean 4h range over 5 days, times the bar's volume against its past 5 days, taken together -> kept: the component is that exact product, with both bases at 30 bars and excluding the current bar.
- Outcome: the price rises over the next 12 hours, more as depth and volume grow together -> kept: a long position held 3 bars, sized by the product.
- Verdict transfer: yes: the forecast is the idea's own product, so it is non-zero only on breakout bars, and its 12h outcome is measured directly.
Forecast: The forecast is one component, `BreakoutInMeanRangesVolumeRatioComponent`, with `period` 6, `base_period` 30 and `volume_period` 30. It computes max(0, close − prior 24h high) / prior 5-day mean bar range × volume / prior 5-day mean volume. - It is exactly 0 on every bar that does not close above the prior 24h high, so the book holds nothing outside the situation. - On a breakout bar it is positive and grows continuously with depth and volume together. It meets 0 smoothly at a margin of 0, so the position has no cliff. - It is standardised over its own past 60 values (min_periods 20), then clipped at 0, because the brief says long only. - It is never negative.
Config: 137-01_deep-heavy-breakout-joint-continuation_4h_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 3 bars
- Main measure: The unusual move per case over 3 bars. A case is a rise of the forecast of at least 2 points, read once per 3-bar grid cell. The unusual move is the coin's 3-bar return from the signal bar's close minus the coin's mean 3-bar return over all windows (holding the coin). It is averaged over cases, with t computed on per-day summed deviations. All measures are before costs.
- Supporting check: Split the cases at the median of the signal bar's recorded raw component value (`last_history_value`). The mean unusual move of the upper half minus that of the lower half must be above 0.
- Confirm: The mean unusual move is above 0 with t ≥ 2, over at least 30 distinct days, and the supporting check is above 0.
- Reject: The mean unusual move is below 0 with t ≤ −2, over at least 30 distinct days.
- Inconclusive: Any of the following is inconclusive: - t between −2 and 2; - t ≥ 2 while the upper half does not beat the lower half; - fewer than 30 distinct days with cases.
