---
idea: 133-05_negative-funding-precedes-rise
brief: 133_crowded-funding-positioning-unwinds
data-instruments: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 39ca1b5c0c6c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's perpetual funding over the last day is negative, and the more deeply negative the stronger -> kept: the day's funding in bp, sign flipped, zero when funding is not negative, graded by its depth.
- Comparison: none -> kept
- Outcome: the coin's price rises over the next 5 days, more after deeper negative funding -> kept: a long position held 5 daily bars, sized by the depth.
- Verdict transfer: yes: the forecast is the idea's own funding depth, and the long position is held over the idea's 5-day horizon.
Forecast: The forecast uses `FundingRateComponent` with `period` 1, which on daily bars is the day's funding in basis points with the sign flipped, so it is positive when funding is negative. Three steps follow: - `standardise` (window 60, min_periods 20) puts that value on the scale of its own past absolute size. - `clip` with min 0 sets the forecast to 0 whenever funding is zero or positive. The book holds nothing outside negative funding and never goes short. - `signed_power` with exponent 2 (pivot 10) is the graded dead zone for "deeply". Mildly negative funding gives a near-zero long, and funding far below zero against its usual size gives a growing long, up to the cap of 20.
Config: 133-05_negative-funding-precedes-rise_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: Cases are the non-overlapping 5-bar grid bars of each window where the forecast is above 0. For each case, the coin's return over the next 5 bars, minus the coin's mean 5-bar return over all its windows (holding the coin). The measure is the forecast-weighted mean of that excess return, with its t taken with cases of the same day summed together.
- Supporting check: Across the same cases, the least-squares slope of the excess 5-bar return on the forecast is above 0.
- Confirm: The forecast-weighted mean excess return is positive with t ≥ 2, and the supporting slope is above 0.
- Reject: The forecast-weighted mean excess return is negative with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or a confirming t with a slope at or below 0, is inconclusive. Fewer than 30 distinct days with cases is also inconclusive, whatever the t.
