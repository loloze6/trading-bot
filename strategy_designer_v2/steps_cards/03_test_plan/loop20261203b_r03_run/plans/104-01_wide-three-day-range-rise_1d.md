---
idea: 104-01_wide-three-day-range-rise
brief: 104_rising-agitated-multiday-range-stretch-lifts
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a rising, agitated market, with a wide 3-day high-to-low range against the 20-day average daily range -> adapted: the regime is the header's (rising agitated), and inside it the range multiple is graded (the wider the range, the larger the long).
- Comparison: wider multi-day ranges against narrower ones -> kept: the 3-day range over the mean daily range of 20 days, compared across its values.
- Outcome: a larger rise over the next 5 days -> kept: the 5-bar forward return, long only.
- Verdict transfer: yes: the test measures the idea's own ratio, in its regime, against its 5-day rise.
Forecast: The forecast uses RangeCompressionRatioComponent with short_period 3, long_period 20, base "mean_bar_range", form "width" and exclude_current 0. It computes the high-to-low range of the last 3 days, bar t included, divided by the mean daily high-to-low range of the last 20 days. The forecast is that value standardised against its own past 60 values, with min_periods 20. The ratio is always positive, so the forecast is always long. It sits near +10 for a usual 3-day stretch, rises towards the +20 cap as the stretch widens, and shrinks towards 0 as the stretch narrows. It is never negative, which keeps the brief's long-only rule. Step 3's code adds the rising agitated regime, so the book is flat outside that regime.
Config: 104-01_wide-three-day-range-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Use only bars where regime_trend is rising and regime_agitation is agitated. Sample them on each window's non-overlapping 5-bar grid. For each case, take the coin's 5-bar forward return minus the coin's mean 5-bar return over all its windows (holding the coin). Compare cases whose forecast is above the regime cases' median forecast with cases at or below it, using Welch's t (upper minus lower).
- Supporting check: none
- Confirm: The upper half's excess 5-day return beats the lower half's with Welch t >= 2.
- Reject: The upper half's excess 5-day return is below the lower half's with Welch t <= -2.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is any test with fewer than 30 grid cases in either half.
