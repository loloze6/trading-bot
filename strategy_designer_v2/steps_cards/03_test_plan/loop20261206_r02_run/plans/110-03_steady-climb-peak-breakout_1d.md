---
idea: 110-03_steady-climb-peak-breakout
brief: 110_rising-calm-old-peak-clearance
data-instruments: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, a close above an earlier peak that had stood for weeks -> kept: a regime rule fires on a close above the prior 60 closes, with no new 60-day closing high in the 20 bars before it; the code adds the rising-calm regime.
- Comparison: the smaller the daily swings over the 20-day climb, the larger the rise -> adapted: graded, using the 20-day volatility of daily returns against its past-year mean, inverted, so a calmer climb gives a larger position.
- Outcome: the coin rises over the next 20 days -> kept: each break bet is held 20 daily bars and judged against the coin's normal drift.
- Verdict transfer: yes: the test measures the idea's own break bars, its 20-day rise and its calmness grading, so a confirmation or a rejection carries over to the idea.
Forecast: The forecast is zero on every bar except a break bar inside the rising-calm regime. - Break bar: the close is above each of the prior 60 closes, and none of the prior 20 bars made such a 60-day closing high. The earlier peak has therefore stood for weeks. - Size on a break bar: HighProximityVolatilityRatioComponent with period 2, vol_period 20 and vol_lookback 365. On a break bar its proximity factor is exactly 100, so the value is 100 x (the mean of the past year's 20-day volatility / the 20-day volatility ending at the break). - Scaling: this value is standardised against its own past 365 values, so a climb as calm as usual gives about +10. - Growth: the position grows smoothly as the 20-day swings fall below their usual level and shrinks as they rise above it. - Sign: the forecast is always positive (long only) and zero outside the break bars. The 20-bar holding period then keeps each bet for the idea's horizon.
Config: 110-03_steady-climb-peak-breakout_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: The mean unusual move over the cases (the break bars where the forecast rises by 2 or more). The unusual move is the coin's 20-bar return from the break close minus the coin's mean 20-bar return over all windows, inside the window. Its t is computed with the cases of one day taken together.
- Supporting check: Among the cases, those with a forecast above the median have a higher mean unusual move than those below it (the difference is above 0).
- Confirm: The mean unusual move is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The mean unusual move is below 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive, as is a confirming main measure whose check fails. Fewer than 30 cases on distinct days is also inconclusive.
