---
idea: 097-03_rise-times-close-height-fade
brief: 097_choppy-calm-strong-close-fades
data-instruments: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 4650f2961074
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: an up day in a choppy, calm market, scored by its rise against the 30-day average daily range times the close's height in the day's range -> kept
- Comparison: the rise against its 30-day average daily range, and a fade beyond the regime's own drift -> kept
- Outcome: the price falls over the next 2 days, more for a bigger rise closing nearer its high -> kept
- Verdict transfer: yes: the forecast is exactly the idea's product, is short only on up days inside the regime, and is held 2 days.
Forecast: One component, FallCloseLocationComponent with side "up", base "mean_bar_range", vol_period 30 and exclude_current 1. Its raw value is the day's rise, max(0, close − prior close), divided by the mean daily high-low range of the prior 30 days, times (close − low) / (high − low). It is standardised over its own past 60 values and then negated. The forecast is therefore 0 on every down or flat day. On an up day it is negative, and it grows in size with both the rise in usual ranges and the close's height in the day's range: a big rise closing at its high gives the largest short. It is never positive, which keeps the book short only. Step 3's code adds the choppy calm regime, so the book is flat outside that regime.
Config: 097-03_rise-times-close-height-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: The unusual move of the cases. A case is a short bet: a rise of the forecast's size by at least 2 points, read once per 2-bar grid cell. Each case gives the coin's 2-day return from the signal's close, minus the coin's normal 2-day drift, taken in the short direction. Its mean, and its t, are computed with the cases of one day pooled. This measure is before costs and against holding the coin.
- Supporting check: Split the cases at the median of |forecast| on the signal bar. The mean unusual move of the larger half must exceed that of the smaller half, which tests that the fade grows with the idea's strength.
- Confirm: The mean unusual move is positive with t ≥ 2, and the supporting check passes.
- Reject: The mean unusual move is negative with t ≤ -2.
- Inconclusive: Anything else is inconclusive. This covers a t between -2 and 2, and a t ≥ 2 where the larger half does not fade more than the smaller half. At least 30 distinct days carrying cases are required; with fewer, the test is inconclusive whatever the t.
