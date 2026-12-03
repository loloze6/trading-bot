---
idea: 104-04_wide-three-day-rise-continues
brief: 104_rising-agitated-multiday-range-stretch-lifts
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 2566d61df44e
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: rising agitated market, close higher than 3 days ago, 3-day high-low range against the 20-day average daily range -> adapted: the higher close is a detector rule, and inside it the forecast is graded by the range multiple.
- Comparison: the 3-day range against the 20-day mean daily range -> kept
- Outcome: a larger rise over the next 5 days -> kept
- Verdict transfer: yes: the test confirms or rejects the idea only if 5-day returns grow with the range multiple when a 3-day rise happens in rising agitated markets.
Forecast: The regime detector selects a bar only when the close is above the close 3 bars earlier (3-bar price change above 0). On other bars the book is flat. Step 3's code also keeps it flat outside rising agitated markets. On a selected bar the forecast is the 3-bar range divided by the mean daily range of the last 20 bars: max(high) minus min(low) over bars t-2 to t, over the mean of (high minus low) over bars t-19 to t. This ratio is standardised against its own past 60 values, so a usual multiple gives about +10 and twice the usual gives up to +20. The forecast is always positive (long only) and grows in proportion to the range multiple. It is zero outside the situation.
Config: 104-04_wide-three-day-rise-continues_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Use the cases where the forecast is above 0, on the non-overlapping 5-bar grid of each window. For each case, take the coin's 5-bar return from that close, minus the coin's mean 5-bar return over all its windows. Regress this excess return on the forecast and read the t of the slope.
- Supporting check: The mean excess 5-bar return over the same cases is above 0, with a t of 2 or more.
- Confirm: The slope's t is 2 or more and the supporting check passes.
- Reject: The slope's t is -2 or less, or the mean excess return of the cases has a t of -2 or less.
- Inconclusive: Any result between these is inconclusive, including a slope t between -2 and 2 or a positive slope whose mean-excess check fails. The test needs at least 30 grid cases with a positive forecast; fewer is inconclusive.
