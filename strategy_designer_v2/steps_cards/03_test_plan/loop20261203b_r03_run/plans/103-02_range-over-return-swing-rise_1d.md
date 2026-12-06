---
idea: 103-02_range-over-return-swing-rise
brief: 103_rising-agitated-wide-day-either-way
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a day's high-to-low range, wide against the std of the last 20 daily returns, in a rising agitated market -> kept: RangeInReturnStdComponent (vol_period 20) is (high−low)/close over that std. The regime is added by code.
- Comparison: wider days against narrower days, the range scaled by the usual daily swing -> kept: the position grows with the scaled range, and the outcome is compared across forecast sizes.
- Outcome: a larger rise over the next 5 days -> kept: 5-bar forward return, long only.
- Verdict transfer: yes: the forecast is the idea's own scaled range, and the outcome is its own 5-day rise.
Forecast: Inside the rising agitated regime, take each day's range in usual one-bar moves: RangeInReturnStdComponent, vol_period 20, so (high−low)/close divided by the std of the last 20 daily returns. Standardise it against its own past 60 values (min 20). It is always positive, about +10 for a range of usual width, and up to +20 for a range twice usual or more. The book is therefore long on every regime day, sized by the day's width, and never short. Outside the regime it is 0, which the code adds.
Config: 103-02_range-over-return-swing-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Use regime bars with forecast > 0, sampled on each window's non-overlapping 5-bar grid. Take the 5-bar forward return close[t+5]/close[t]−1 minus the coin's mean 5-bar return over all windows, which removes holding. Compare the top tercile of forecast against the bottom tercile, top minus bottom, with Welch's t.
- Supporting check: The top tercile's mean drift-adjusted 5-bar return is above 0.
- Confirm: Welch t of top minus bottom ≥ 2, and the supporting check passes.
- Reject: Welch t of top minus bottom ≤ −2.
- Inconclusive: Any t between −2 and 2, or t ≥ 2 with the top tercile's drift-adjusted mean ≤ 0. Each tercile needs at least 30 independent grid cases, else the result is inconclusive.
