---
idea: 133-01_high-funding-gap-then-falls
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
- Situation: the coin's funding over the last day sits above its own 90-day average -> adapted: "the further above" is graded as the gap from the prior 90-day mean, in basis points, and is 0 at or below that mean.
- Comparison: the gap against the coin's own average funding over the past 90 days -> kept
- Outcome: the price falls over the next 7 days, more for a larger gap -> kept
- Verdict transfer: yes: a short sized by the funding gap and held 7 days earns, beyond holding, exactly when funding above usual precedes falls that grow with the gap.
Forecast: One component, `FundingRateComponent` with `period` 1 (the day's funding on 1d bars), `base` "prior_mean" and `base_period` 90. It gives (the mean funding of the 90 days before today minus today's funding) x 10000. That value is negative when today's funding sits above its own 90-day average, and more negative the larger the gap. The component is standardised against its own past 91 values, so an average-sized gap reads about 10 in absolute value, capped at 20. It is then clipped at a maximum of 0. The forecast is a short that grows continuously with how far funding sits above its usual level. It is 0 when funding is at or below that level, and it is never long. There is no regime.
Config: 133-01_high-funding-gap-then-falls_1d_config.json
Criterion:
- Horizon: 7 bars
- Main measure: The grid is the non-overlapping 7-bar grid of each window. Each case is a grid bar with a forecast below 0. For each case, take the coin's 7-bar return minus the coin's mean 7-bar return over all its windows, and multiply it by -1 (the short's direction). Average these over the cases, weighted by |forecast|. The t is the weighted mean over its standard error, with the cases of one day summed together (day-clustered).
- Supporting check: Split the cases into thirds by |forecast|. The mean directional excess return of the top third minus that of the bottom third must be above 0.
- Confirm: The weighted mean directional excess return is positive with t ≥ 2, and the top-minus-bottom third difference is above 0.
- Reject: The weighted mean directional excess return is negative with t ≤ -2. In that case returns after funding above usual are better than usual.
- Inconclusive: Any t between -2 and 2 is inconclusive. A t ≥ 2 whose top-minus-bottom difference is at or below 0 is also inconclusive. The test needs at least 300 cases falling on at least 200 distinct days; with fewer, the result is inconclusive.
