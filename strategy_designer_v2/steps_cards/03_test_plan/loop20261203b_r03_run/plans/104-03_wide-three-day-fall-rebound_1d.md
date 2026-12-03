---
idea: 104-03_wide-three-day-fall-rebound
brief: 104_rising-agitated-multiday-range-stretch-lifts
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 2566d61df44e
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: rising agitated market, close lower than 3 days ago, high-to-low range over those 3 days -> kept: the regime comes from the header, "close below its value 3 bars ago" is a detector rule, and the 3-bar high-low range is read directly.
- Comparison: the 3-day range against the average daily range over the past 20 days -> kept: `RangeCompressionRatioComponent` with `base` "mean_bar_range" and `form` "width" is exactly that ratio.
- Outcome: a larger rise over the next 5 days for a wider range -> kept: long only, graded by the ratio, held 5 bars.
- Verdict transfer: yes: the config builds the idea's own condition and measure, so a confirmed or rejected slope is the idea's.
Forecast: The forecast is computed only on bars where the close is below the close 3 bars earlier (the 3-bar `PriceEvolutionComponent` below 0). The rising agitated regime is added by code; every other bar is flat. On those bars the forecast is the 3-bar range, max(high) minus min(low) over bars t-2..t, divided by the mean daily range (high minus low) over the last 20 bars. This ratio is standardised against its own past 60 values (target 10, cap 20). It is always positive (long only) and grows in proportion to how wide the 3-day stretch is against the usual daily range. A ratio at its usual size gives about +10, twice that size gives up to +20.
Config: 104-03_wide-three-day-fall-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The slope of the coin's 5-bar forward return, minus the coin's mean 5-bar return over all windows, on the forecast. It is taken over the cases: bars with forecast > 0 on the non-overlapping 5-bar grid of each window. Its t is computed with the cases of one day summed together.
- Supporting check: The mean drift-adjusted 5-bar forward return over the same cases, weighted by the forecast, is above 0.
- Confirm: Slope t ≥ 2 and the supporting check passes (weighted mean excess return > 0), with at least 30 cases.
- Reject: Slope t ≤ -2, with at least 30 cases.
- Inconclusive: Any slope t between -2 and 2, or t ≥ 2 with the weighted mean excess return ≤ 0. Fewer than 30 cases on the grid is always inconclusive.
