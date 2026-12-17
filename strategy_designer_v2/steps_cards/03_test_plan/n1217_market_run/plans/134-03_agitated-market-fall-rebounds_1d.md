---
idea: 134-03_agitated-market-fall-rebounds
brief: 134_market-wide-fall-next-day-rebound
data-instruments: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: b68eca8c56ec
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a day on which the crypto market as a whole falls, in an agitated market -> kept: the market's one-day log move from the `market_return` feed, counted only when negative, with the agitated regime added by code.
- Comparison: the fall against the market's usual daily swing over the past 30 days -> kept: the fall divided by the mean absolute daily market move of the 30 days before (`standardise` window 30).
- Outcome: the coin rises over the next day, more the deeper the scaled fall -> kept: a long position held 1 bar, sized by the scaled fall.
- Verdict transfer: yes: the forecast is the idea's scaled market fall, zero on market up days, so the coin's next-day excess return on these bars confirms or rejects the idea.
Forecast: One component, `MarketMoveComponent` with `period` 1, gives the market's log move over the day. `standardise` uses window 30 and min_periods 20, and divides that move by the mean absolute daily market move of the 30 days before it, times 10. `negate` turns the result so a fall reads positive. `clip` at min 0 sets every market up day to 0. So the forecast is 0 when the market rose. On a market down day it is positive, and it grows linearly with the fall in usual daily market moves: a fall of one usual move gives +10, capped at +20. The forecast is long only. The agitated regime is added by code, and the book is flat outside it.
Config: 134-03_agitated-market-fall-rebounds_1d_config.json
Regime: agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: Use every coin-day with forecast > 0. The excess return is the coin's next-day return (close[t+1]/close[t] − 1, within the window) minus that coin's mean daily return over all windows. Take the forecast-weighted mean of the excess return. Its t comes from per-day sums, because all coins share the same market fall on a day.
- Supporting check: Among the in-position days, the mean excess return on the top third of forecast days is above the mean on the bottom third. The difference is top minus bottom and must be greater than 0.
- Confirm: The main measure is positive with t ≥ 2, and the supporting check passes.
- Reject: The main measure is negative with t ≤ −2.
- Inconclusive: Any t between −2 and 2 is inconclusive, and so is a confirming t when the supporting check fails. The test needs at least 100 distinct days with forecast > 0 across the coins; with fewer, the result is inconclusive.
