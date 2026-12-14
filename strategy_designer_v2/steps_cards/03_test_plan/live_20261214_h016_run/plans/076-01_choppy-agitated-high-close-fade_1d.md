---
idea: 076-01_choppy-agitated-high-close-fade
brief: 076_choppy-agitated-close-location-fade
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: e74b78c625b8
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a close near the top of the day's high-low range, in a choppy agitated market -> adapted: "near the top" is made graded from the range's middle; closes in the lower half hold nothing, and the header regime is added by code.
- Comparison: the closer the close is to the high, the larger the fall -> kept: the short grows with the close's distance above the day's mid-range.
- Outcome: price falls over the next day -> kept: a short held 1 bar.
- Verdict transfer: yes: the test shorts exactly the idea's situation, graded by its strength, and measures the next day's fall.
Forecast: The forecast uses one component, the close's position in its own day's high-low range: 2 × (close − low) / (high − low) − 1. This is −1 at the low, 0 at mid-range and +1 at the high. The value is standardised over its past 60 bars and clipped at 0, so a close in the lower half of the range gives no position. It is then damped with signed_power (exponent 2, pivot 10), so a close just above the middle gives a near-zero position. Finally it is negated. The forecast is therefore 0 or negative: a short that grows smoothly and convexly as the close nears the day's high, and is largest with the close at the high. The book is flat outside choppy agitated bars, because code adds the regime.
Config: 076-01_choppy-agitated-high-close-fade_1d_config.json
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: Cases are the bars with forecast below 0, in the regime. For each case, take the next day's coin return minus the coin's mean daily return over all windows, signed for the short. The measure is the mean of this excess gain, weighted by |forecast|, with a t computed with each day's cases summed together.
- Supporting check: Among the cases, the mean signed excess gain of the top third by |forecast| minus that of the bottom third is above 0.
- Confirm: The weighted mean short excess gain is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The weighted mean short excess gain is below 0 with t ≤ −2, meaning high closes are followed by strength beyond the coin's drift.
- Inconclusive: Any t between −2 and 2, or t ≥ 2 with the supporting check failing. The test needs at least 100 distinct case days, else it is inconclusive.
