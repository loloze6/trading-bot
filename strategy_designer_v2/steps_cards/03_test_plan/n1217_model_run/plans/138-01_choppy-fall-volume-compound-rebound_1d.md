---
idea: 138-01_choppy-fall-volume-compound-rebound
brief: 138_choppy-heavy-volume-fall-rebound
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6a88efaa337f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a down day in a choppy market -> kept: the component is 0 on up and flat days, and code adds the choppy regime.
- Comparison: the fall in its 20-day swing times volume against its 20-day average, compounding rather than adding -> kept: the forecast is that product; a regression check tests the compounding.
- Outcome: a rise over the next two days that grows with the product -> adapted: "after" becomes "while", and each bet is held 2 bars.
- Verdict transfer: yes: the forecast grades on exactly the idea's product, only on down days in choppy markets, and the check separates compounding from adding.
Forecast: One component, `VolumeWeightedScaledReturnComponent` (`vol_period` 20, `volume_period` 20). It multiplies the day's return, divided by the std of the last 20 daily returns, by the day's volume over its 20-day mean volume. It is standardised over 60 past values (min 20), negated, then clipped at 0. The forecast is therefore positive only on down days and 0 on up or flat days, so the book is long only. Its size grows with the product of the fall in usual moves and the volume ratio, so a large fall on heavy volume gives the largest long. Outside the choppy regime the book is flat (added by code).
Config: 138-01_choppy-fall-volume-compound-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: The slope of the coin's next-2-bar return, minus that coin's mean 2-bar return over all windows, on the bar's forecast. Sample: bars with a forecast above 0 in the choppy regime, on each window's non-overlapping 2-bar grid. The t is computed with cases of the same day summed together.
- Supporting check: Over the same cases, regress the excess 2-bar return on three terms, each recomputed from close and volume: the fall in 20-day std units, the volume ratio to its 20-day mean, and their product. The product's coefficient must have t ≥ 2.
- Confirm: Main-measure slope t ≥ 2 and the product-coefficient t ≥ 2, with at least 100 cases.
- Reject: Main-measure slope t ≤ -2, or product-coefficient t ≤ -2, with at least 100 cases.
- Inconclusive: Any other result, including a positive slope whose product term has t under 2, or fewer than 100 independent cases.
