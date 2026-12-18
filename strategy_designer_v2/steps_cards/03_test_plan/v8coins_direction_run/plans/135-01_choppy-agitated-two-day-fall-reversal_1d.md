---
idea: 135-01_choppy-agitated-two-day-fall-reversal
brief: 135_choppy-agitated-two-day-move-reverses
data-instruments: XRP, TRX, XMR, CRV, GRT, DOGE, FIL, AVAX, ALGO, NEAR, LTC, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, agitated market, a coin's two-day fall -> kept: the regime comes from the header, and the two-day return counts only when it is a fall.
- Comparison: the fall's size against the coin's usual daily move over the past month -> kept: the two-day return is divided by the standard deviation of the last 30 daily returns.
- Outcome: the coin rises over the next ten days, more after a larger fall -> kept: the long position grows with the scaled fall and is held 10 bars.
- Verdict transfer: yes: the test measures the same scaled fall, in the same regime, against the same ten-day rise.
Forecast: The forecast uses VolatilityScaledReturnComponent with period 2, vol_period 30 and lag 0. It is the two-day return divided by (the standard deviation of the last 30 daily returns × √2). It is standardised over its own past 60 values (min_periods 20), then negated so that a fall reads positive, then clipped at 0. The result is long only. It is zero after a two-day rise or a flat two days. After a fall it is positive and grows linearly with the fall's size in usual daily moves, capped at 20. Step 3's code adds the choppy agitated regime, so the book is flat outside that regime.
Config: 135-01_choppy-agitated-two-day-fall-reversal_1d_config.json
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The cases are bars with forecast > 0, taken on each window's non-overlapping 10-bar grid. For each case, take the coin's 10-day return from that close and subtract the coin's mean 10-day return over all its windows (holding). The main measure is the mean of these excess returns weighted by the forecast, with its t; cases on the same day are summed into one piece of evidence.
- Supporting check: Across the cases, the least-squares slope of the excess 10-day return on the forecast is above 0, so a larger fall is followed by a larger rise.
- Confirm: The forecast-weighted mean excess 10-day return has t ≥ 2 and the supporting slope is above 0.
- Reject: The forecast-weighted mean excess 10-day return has t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is t ≥ 2 with a slope at or below 0. Fewer than 30 cases, or fewer than 20 distinct days, is also inconclusive.
