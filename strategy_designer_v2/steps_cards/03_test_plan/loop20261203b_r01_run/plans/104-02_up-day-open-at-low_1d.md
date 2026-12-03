---
idea: 104-02_up-day-open-at-low
brief: 104_choppy-agitated-no-dip-up-day-continues
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: d47f1db0e1e9
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: an up day, its open near the day's low as a share of its high-low range -> kept: an up day (close above open) is a regime rule, and nearness is (high − open) / (high − low), the body share plus the upper-wick share.
- Comparison: open nearer the low against open further from it (deeper dips) -> kept: the forecast grows with the nearness, so the position size is the comparison.
- Outcome: a larger rise over the next 3 days, long -> kept: held 3 bars, long only.
- Verdict transfer: yes: the same day shape, held for the same 3 days, inside the same regime.
Forecast: The forecast is not zero only in the regime the header names (code adds it) and on a day that closes above its open. Up days are detected in the regime detector: the bar's downward body (`BarBodySizeComponent` "drop") is 0 and its body is above 0. Inside that regime the forecast is the equal-weight mean of two shares: - the day's body share of its range (`BarBodySizeComponent` "body" "range"); - its upper-wick share of its range (`UpperWickComponent` "range"). On an up day the two shares add to (high − open) / (high − low): 1 when the day opened at its low, smaller the deeper it dipped below its open. Each share is standardised over its last 60 values (`min_periods` 20). Both shares are never negative, so the forecast is long only: about +10 for a usual up day, up to +20 for an open at the low. On every other bar the forecast is 0.
Config: 104-02_up-day-open-at-low_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The slope of the coin's 3-bar return after the case bar, minus the coin's mean 3-bar return over all windows, regressed on the case's forecast. - A case is a bar with forecast > 0, keeping the first in each 3-bar grid cell of a window. - The t is computed with cases summed per day.
- Supporting check: The forecast-weighted mean excess 3-bar return over all cases is above 0. This judges the idea against holding the coin.
- Confirm: The slope's t is 2 or more and the supporting check passes.
- Reject: The slope's t is −2 or less.
- Inconclusive: Any slope t between −2 and 2, or a t of 2 or more with a failed supporting check. A run with fewer than 100 cases or fewer than 60 distinct days is inconclusive whatever its t.
