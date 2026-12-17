---
idea: 134-02_burst-fall-rebounds
brief: 134_intraday-volume-concentration-separates-forced-flow
data-instruments: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM
data-bar: 1h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a 24-hour fall with most of the day's volume in its one or two busiest hours -> adapted: "after" becomes "while": a regime holds while the 24-bar return is below 0 and the top-2 hourly volumes hold at least half (0.5) of the 24-bar volume.
- Comparison: it rebounds more the larger the fall and the larger the top-hours' volume share -> adapted: the forecast is the weighted mean of the standardised fall and the standardised share, not their product.
- Outcome: price rebounds (rises) over the next two days -> kept: long only, each bet held 48 bars.
- Verdict transfer: yes: the regime is the idea's situation and the forecast grows with both strengths the idea names, so a confirm or reject of the long rebound inside it transfers to the idea.
Forecast: The forecast is zero unless two conditions both hold. The 24-bar (24h) return must be negative, and the two largest hourly volumes of the last 24 bars must hold at least 0.5 of the 24-bar volume, which is "most of the day's volume". Inside that situation the forecast is long only and is the equal-weight mean of two graded parts: - The size of the fall: the 24-bar percent return, standardised over its past 60 values, negated and clipped at 0. - The top-2 volume share: TopVolumesShare with period 24 and top_k 2, standardised over its past 60 values. It is always positive. The forecast grows as the fall deepens and as the busiest two hours carry more of the day's volume. It is never below zero.
Config: 134-02_burst-fall-rebounds_1h_config.json
Criterion:
- Horizon: 48 bars
- Main measure: For each case (a bet, read once per 48-bar grid cell), take the coin's 48-bar return from the signal bar's close, minus the coin's normal 48-bar drift over all its windows. Measure its mean and its t, with the cases of one day pooled.
- Supporting check: The mean excess return of cases with a forecast above the cases' median minus that of cases below it is above 0.
- Confirm: The mean excess 48-bar return is positive with a t of 2 or more, and the supporting check passes.
- Reject: The mean excess 48-bar return is negative with a t of -2 or less.
- Inconclusive: Any t between -2 and 2, or a confirming t with the check failing, is inconclusive. A result needs at least 30 distinct days with cases; with fewer it is inconclusive.
