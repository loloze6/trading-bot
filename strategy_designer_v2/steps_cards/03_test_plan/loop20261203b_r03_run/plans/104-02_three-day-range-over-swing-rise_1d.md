---
idea: 104-02_three-day-range-over-swing-rise
brief: 104_rising-agitated-multiday-range-stretch-lifts
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 2566d61df44e
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, agitated market, the coin's high-to-low range over the last 3 days, against the volatility of its daily returns over the past 20 days -> replaced: no component gives a multi-day high-low range over the std of daily returns.
- Comparison: wider stretches against narrower ones, graded -> adapted: the forecast is graded by the stretch, long only, flat outside rising agitated.
- Outcome: the coin rises more over the next 5 days, the wider the stretch -> kept: 5 bars on 1d bars.
- Verdict transfer: no: the closest substitutes measure a different quantity, so their verdict would not transfer to the idea.
Reason: The idea needs (max high − min low over the last 3 bars) / close, divided by the 20-day std of daily returns. That uses only the coin's own bars. No catalogue component computes it, and no composition does either: `RangeInReturnStdComponent` reads one bar only. `RangeCompressionRatioComponent` ("width", "mean_bar_range") divides by the mean bar range, not the return std. A weighted sum of two separately standardised `VolatilityScaledDistanceFromHighComponent` readings (from the 3-day low and from the 3-day high) is not proportional to the range, because each is scaled by its own past mean.
