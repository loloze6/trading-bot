---
idea: 103-01_wide-range-day-rise
brief: 103_rising-agitated-wide-day-either-way
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a day's high-to-low range is wide against the coin's 20-day average daily range, in a rising, agitated market -> adapted: graded by the day's range over its 20-day mean range (bar t included), inside the regime that code adds
- Comparison: the coin's average daily range over the past 20 days, and its normal drift -> kept
- Outcome: the coin rises over the next 5 days, by more after a wider day -> kept
- Verdict transfer: yes: the position follows the range multiple inside the named regime, held 5 days, so the test confirms or rejects exactly the stated relation.
Forecast: One component, the day's high-to-low range divided by the mean daily high-to-low range of the last 20 days (bar t included). It comes from `RangeCompressionRatioComponent` (short_period 1, long_period 20, base "mean_bar_range", form "width"). It is standardised against its own past 60 values. It is always positive, so the book is long only. It sits near +10 on a day of usual width, up to +20 on a day about twice as wide as usual or more, and near 0 on a very narrow day. The position therefore grows with the day's width. The regime filter (rising agitated) is added by code, and the forecast is 0 outside it.
Config: 103-01_wide-range-day-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Use the bars of the regime only, on a non-overlapping 5-bar grid per window. Take each coin's 5-bar forward return minus that coin's mean 5-bar return over all windows. Regress this excess return on the forecast (post_pipeline_value) and read the slope with its t. Days are pooled: the cases of one day are summed.
- Supporting check: Run the same slope on the grid cases whose day closed below the prior close only. It must be positive (above 0). This checks that the effect is not limited to up days.
- Confirm: The main slope has t ≥ 2 and the down-close slope is above 0.
- Reject: The main slope has t ≤ -2.
- Inconclusive: Any main slope t between -2 and 2 is inconclusive. A main t ≥ 2 with a down-close slope ≤ 0 is also inconclusive. The test needs at least 100 grid cases in the regime, with at least 30 of them on down-close days; fewer is inconclusive.
