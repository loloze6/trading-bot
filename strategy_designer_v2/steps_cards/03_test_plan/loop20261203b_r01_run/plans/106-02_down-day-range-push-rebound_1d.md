---
idea: 106-02_down-day-range-push-rebound
brief: 106_choppy-agitated-down-day-range-floor-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 7874fffffb67
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a down day in a choppy, agitated market -> kept: the regime is added by code, and the component is exactly 0 on any bar that did not close down.
- Comparison: the day's fall from the previous close, against the coin's 20-day high-to-low range -> kept: the fall divided by the 20-bar high-low range, graded by its size.
- Outcome: the coin rises over the next 3 days, more after larger falls -> kept: 3-bar horizon, long only.
- Verdict transfer: yes: the forecast is the idea's own ratio, only on down days and only in its regime, held for its 3-day horizon.
Forecast: One component, `BarFallInWindowRangeComponent` with `period` 20. It is the day's fall from the previous close (close[t-1] − close[t], 0 on up or flat days) divided by the highest high minus the lowest low of the last 20 bars. `standardise` (window 60, min_periods 20) scales it against its own past values. The forecast is 0 on every day that did not close down. On a down day it is positive, and it grows linearly with the share of the 20-day range the fall covered, capped at +20. It is never negative (long only), and code keeps it at 0 outside choppy agitated bars.
Config: 106-02_down-day-range-push-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The cases are bars with forecast > 0, inside the regime, on the non-overlapping 3-bar grid of each window. For each case, take the coin's 3-bar forward return minus the coin's mean 3-bar return over all its windows (holding). The measure is the forecast-weighted mean of that excess return. Its t is computed with cases on the same day pooled into one piece of evidence.
- Supporting check: Split the cases at the median forecast. The upper half's mean excess 3-bar return minus the lower half's must be above 0, so the rise grows with the fall's share of the range.
- Confirm: The forecast-weighted mean excess return is positive with t ≥ 2, and the upper-half minus lower-half difference is above 0.
- Reject: The forecast-weighted mean excess return is negative with t ≤ −2: deeper down days are followed by a fall relative to holding.
- Inconclusive: Any t between −2 and 2, or t ≥ 2 with the supporting check failing. Fewer than 30 cases (or cases on fewer than 30 distinct days) is inconclusive whatever the t.
