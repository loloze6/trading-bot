---
idea: 133-04_heavy-volume-lower-sweep-reversal
brief: 133_intraday-stop-sweep-reversal
data-instruments: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a 4h bar's low goes below the lowest low of the prior 24 hours and the bar closes back above it -> adapted: kept as a regime (low[t] under the prior 6-bar low and close at or above it), with "after the bar" made "on that bar's close".
- Comparison: that bar's volume against the coin's average 4h volume over the past 5 days -> kept: volume[t] over the mean of the prior 30 bars' volume.
- Outcome: the rise over the next 12 hours is larger the heavier the volume -> kept: the 3-bar return after the sweep bar, a long position sized by the volume ratio and held 3 bars.
- Verdict transfer: yes: the book is long only on sweep-and-reclaim bars, sized by the volume ratio, so a 3-bar excess return that grows with that size is the idea, and one that shrinks with it refutes the idea.
Forecast: The regime detector selects only the bars where ReclaimedPriorLowPierceDepthComponent (period 6, the prior 24h low, current bar excluded) is above 0. Those are the bars whose low pierced the prior 6-bar low and whose close is at or above that low. On all other bars the forecast is 0. On a sweep bar the forecast is VolumeRatioComponent (period 30, exclude_current 1): the bar's volume over the mean volume of the prior 30 bars (5 days). It is standardised over 60 bars, so it is always positive. A sweep bar on usual volume gives about 10, a heavy one up to 20, and a thin one close to 0. The forecast is long only and grows with the volume ratio.
Config: 133-04_heavy-volume-lower-sweep-reversal_4h_config.json
Criterion:
- Horizon: 3 bars
- Main measure: The cases are the sweep bars (bars with a nonzero forecast), with at most one case per 3-bar grid cell. For each case, take the coin's 3-bar return close[t+3]/close[t]-1 within the window, minus the coin's mean 3-bar return over all its windows. Measure the least-squares slope of this excess return on the case's forecast (volume_ratio post_pipeline_value), with its t computed with cases on the same day taken together.
- Supporting check: The mean excess 3-bar return of the cases in the top third of forecast is above 0.
- Confirm: The idea is confirmed when both hold: - the slope is positive with t ≥ 2; - the top-third mean excess return is above 0.
- Reject: The slope is negative with t ≤ -2.
- Inconclusive: These results are inconclusive: - a slope with |t| < 2; - a positive slope with t ≥ 2 but a top-third mean excess return at or below 0; - fewer than 150 cases across all coins and windows.
