---
idea: 096-02_large-fall-against-swing-continues
brief: 096_calm-uptrend-shock-deleveraging
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, a day closing near its low with a one-day fall large against the past 30 days' usual daily move -> adapted: a regime rule keeps only days with a fall of at least 2 usual moves (30-day return standard deviation) and a close in the bar's lowest quarter; inside the regime the short is graded by fall size times nearness to the low.
- Comparison: the larger the fall against the usual move, the larger the later decline -> kept: the position is graded by the fall in prior-30-day standard deviations times the close's nearness to the low.
- Outcome: a further fall over the next 5 days -> kept: a short held 5 bars, judged on the coin's 5-day return against its normal drift.
- Verdict transfer: yes: the book is short only on such shock days in rising calm markets and grows with the shock, so its 5-day result answers the idea both ways.
Forecast: The test acts only on bars in the rising calm regime, which code adds, where the day's return is 2 or more 30-day standard deviations down (VolatilityScaledReturnComponent, period 1, vol_period 30, at or below -2) and the close sits in the lowest quarter of the bar's range (CloseLocationInRangeComponent "low" at or below 0.25). On those bars the forecast is minus the standardised FallCloseLocationComponent (vol_period 30, base "std", exclude_current 1). That component is the day's fall in standard deviations of the prior 30 daily returns, times (high − close) / (high − low). The forecast is therefore negative (short), larger the deeper the fall and the nearer the close to the low, and capped at -20. On every other bar it is 0. It never goes long.
Config: 096-02_large-fall-against-swing-continues_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Cases are the short signals (a fall of the forecast by at least the 2-point band), one per 5-bar grid cell. For each case, take the coin's 5-bar return from the signal's close minus the coin's normal 5-bar drift over all windows, in the short direction. Its t is computed with the cases of one day summed into a single deviation.
- Supporting check: Across the cases, the slope of that short-direction unusual 5-bar move on the size of the forecast is above 0.
- Confirm: The mean short-direction unusual move is positive with t ≥ 2 (days clustered), and the supporting slope is above 0.
- Reject: The mean short-direction unusual move is negative with t ≤ -2, meaning the shock rebounds.
- Inconclusive: Any t between -2 and 2, or t ≥ 2 with a slope at or below 0. A verdict needs at least 30 cases on at least 20 distinct days; fewer is inconclusive.
