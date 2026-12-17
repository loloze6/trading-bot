---
idea: 133-02_low-funding-gap-then-rises
brief: 133_crowded-funding-unwinds
data-instruments: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: ab88bc1f3c30
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's funding over the last day sits below its own level -> adapted: graded by the gap's size, zero at or above the average
- Comparison: its own average funding over the past 90 days -> kept
- Outcome: price rises over the next 7 days, more for a larger gap -> kept
- Verdict transfer: yes: the forecast is the funding gap below the prior 90-day mean, long only and graded, held 7 days, so its link to the next 7 days' excess returns is the idea's claim.
Forecast: One component, `FundingRateComponent` with `period` 1, `base` "prior_mean" and `base_period` 90 on daily bars. It computes the mean daily funding of the 90 days before today minus today's funding, in basis points. It is positive when today's funding sits below its 90-day average. `standardise` (window 91, min_periods 23) puts it on the forecast scale against its own past size. `clip` with `min` 0 keeps only the below-average side, as the idea states. The forecast is 0 when funding is at or above its 90-day average. It rises continuously, up to 20, as funding falls further below that average. It is never negative.
Config: 133-02_low-funding-gap-then-rises_1d_config.json
Criterion:
- Horizon: 7 bars
- Main measure: The sample is the non-overlapping grid of each window (bars 0, 7, 14, ...) over all coins. For each grid bar, take the coin's return from the close to 7 bars later, inside the window, minus that coin's mean 7-bar return over all its windows. Regress this excess return on the bar's recorded `forecast`. The t of the slope is computed with the cases of one date taken together.
- Supporting check: Take the grid bars in the top quarter of positive forecasts. Their mean excess 7-bar return, measured as above, is above 0.
- Confirm: The idea is confirmed when the slope is positive with t ≥ 2 and the supporting check passes.
- Reject: The idea is rejected when the slope is negative with t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a slope with t ≥ 2 when the supporting check fails. The test needs at least 300 grid cases with a positive forecast, on at least 100 distinct dates; with fewer, the result is inconclusive.
