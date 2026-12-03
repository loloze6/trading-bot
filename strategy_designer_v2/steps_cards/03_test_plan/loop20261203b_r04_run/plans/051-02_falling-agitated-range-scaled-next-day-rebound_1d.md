---
idea: 051-02_falling-agitated-range-scaled-next-day-rebound
brief: 051_agitated-downtrend-falls-rebound-next-day
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a down day in a falling, agitated market -> adapted: the regime is the header's `falling agitated`, and "after a down day" becomes "on a down day's close" (zero position on up days).
- Comparison: the rise is larger the larger the fall, measured in 30-day average daily high-low ranges -> kept: the fall is divided by the 30-day mean high-low range, and the position is graded by it.
- Outcome: the coin rises over the next day -> kept: long, held 1 bar.
- Verdict transfer: yes: the forecast is the idea's own scaled fall inside the idea's own regime, judged on the next day's return.
Forecast: One component, `BreakoutInMeanRangesComponent` (period 1, source "close", extreme "high", side "below", high_current 0, base_period 30, base_exclude_current 0). It reads max(0, close[t-1] − close[t]) / mean(high − low over the last 30 days). This is the day's fall in units of the 30-day average daily range, and it is 0 on up and flat days. It is standardised against its own past 60 values (target 10, cap 20) and clipped at 0, so the forecast is long-only. The forecast is zero on non-down days and grows linearly with the scaled size of the fall. Step 3's code adds the falling-agitated regime, and the book is flat outside it.
Config: 051-02_falling-agitated-range-scaled-next-day-rebound_1d_config.json
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: On bars with forecast > 0, take the next-day excess return: close[t+1]/close[t] − 1 minus the coin's mean daily return over all its windows. Take its mean weighted by the forecast, with a t computed with cases of one day summed together.
- Supporting check: The mean excess return of cases in the top half of forecast must be above that of the bottom half, with Welch t ≥ 1. This checks that the rise grows with the scaled fall.
- Confirm: The forecast-weighted mean excess return is > 0 with t ≥ 2, and the supporting check passes.
- Reject: The forecast-weighted mean excess return is < 0 with t ≤ −2.
- Inconclusive: Any result with t between −2 and 2 is inconclusive. A main t ≥ 2 with a failed supporting check is also inconclusive. Fewer than 30 distinct days with cases is inconclusive whatever t is.
