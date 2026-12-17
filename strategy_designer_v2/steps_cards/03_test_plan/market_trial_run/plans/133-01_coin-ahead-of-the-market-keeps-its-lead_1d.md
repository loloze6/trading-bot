---
idea: 133-01_coin-ahead-of-the-market-keeps-its-lead
brief: 133_a-coin-ahead-of-the-market-stays-ahead
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 1505deb65340
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's rise over the last 20 days, more or less than the market's -> adapted: graded by the size of the lead, through CoinAgainstMarketComponent with period 20; the market feed is the equal-weight move of the 25 group coins, a close proxy for "the other large coins".
- Comparison: the coin's 20-day move against the market's average move -> kept: the coin's log move minus the summed market_return.
- Outcome: the coin keeps rising more than the market over the next 5 days, more so the larger its lead -> kept: the next 5-day coin-minus-market log move, recorded by a zero-weight CoinAgainstMarket(5) component.
- Verdict transfer: yes: the test measures the relative move the idea predicts, graded by the lead the idea names.
Forecast: The forecast is the coin's 20-day log return minus the market's summed log return over the same 20 days (CoinAgainstMarketComponent, period 20). It is standardised over its past 60 values (min_periods 20). It is positive and long when the coin leads the market, and negative and short when it lags. It is 0 when the coin's move equals the market's, and it grows with the size of the lead, capped at ±20. A second component, CoinAgainstMarketComponent with period 5 at weight 0, only records the realised 5-day relative move for the measure. It does not change the forecast.
Config: 133-01_coin-ahead-of-the-market-keeps-its-lead_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: Each window is sampled on a non-overlapping 5-bar grid. The forecast at bar t is regressed on the next relative move: rel5's last_history_value at bar t+5, minus the coin's mean 5-day relative move over all its windows. All coins are pooled. The slope's t counts cases on the same day as one piece of evidence.
- Supporting check: The mean of sign(forecast) × next relative move (same demeaning, same grid) is above 0.
- Confirm: The slope's t is 2 or more, and the supporting mean is above 0.
- Reject: The slope's t is -2 or less.
- Inconclusive: A slope t between -2 and 2, or a t of 2 or more with the supporting mean at or below 0. At least 300 distinct days with cases are needed, else inconclusive.
