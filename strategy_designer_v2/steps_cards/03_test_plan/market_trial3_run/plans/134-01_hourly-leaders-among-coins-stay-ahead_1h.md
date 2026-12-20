---
idea: 134-01_hourly-leaders-among-coins-stay-ahead
brief: 134_coins-leading-the-hour-keep-leading
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1h
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 1505deb65340
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's average hourly place among the market's coins over the last 24 hours is near the top or near the bottom -> kept: the 24-bar mean of `coin_rank` is a regime condition at the top or bottom quintile of place (≥ 0.8 or ≤ 0.2). Inside that condition the forecast is graded by the place.
- Comparison: the coin's moves against the other coins' moves, and its later move against the market's -> kept: `coin_rank` gives the place, and the coin's 6-bar log move minus the market's 6-bar move gives the outcome. Both come from the coin's data feeds.
- Outcome: over the next 6 hours the coin keeps doing better than the market near the top and worse near the bottom, by more the higher its place -> kept: the coin's 6-bar move against the market is read 6 bars after each case.
- Verdict transfer: yes: the test measures the same place, at the same levels, against the same market move over the same 6 hours, in both directions.
Forecast: The regime detector reads `CoinRankAmongCoinsComponent` (period 24), which is the coin's mean hourly place among the market's coins over 24 hours, minus 0.5. A bar is in the situation when that value is at or above +0.3 or at or below −0.3, the top or bottom quintile of place. Outside the situation the forecast is exactly 0. Inside it, the forecast is the same 24-bar rank, standardised. It is positive near the top and negative near the bottom, and it grows with how far the place sits towards the top or the bottom. A second component, `CoinAgainstMarketComponent` (period 6), measures only and adds nothing to the forecast: - inside the situation it has weight 0; - outside the situation it is paired with its own negated copy at equal weight, so the forecast there is exactly 0. This way the coin's 6-bar move against the market is recorded on every bar.
Config: 134-01_hourly-leaders-among-coins-stay-ahead_1h_config.json
Criterion:
- Horizon: 6 bars
- Main measure: Cases are the bars at positions 0, 6, 12, ... of each window where the forecast is not 0 and bar t+6 lies in the same window. For each case, take the coin's move against the market over the next 6 bars (`fwd` `last_history_value` at bar t+6) and subtract the coin's mean of that value over all its grid bars, which removes holding's own relative drift. Then multiply by the sign of the forecast at t. The measure is the mean of this signed excess relative move, with a t-statistic whose cases on the same day are summed together.
- Supporting check: Across the cases, the least-squares slope of the excess relative move at t+6 on the forecast at t is above 0.
- Confirm: The mean signed excess relative move is above 0 with t ≥ 2, and the supporting slope is above 0.
- Reject: The mean signed excess relative move is below 0 with t ≤ −2.
- Inconclusive: The idea is neither confirmed nor rejected when: - t is between −2 and 2; - t ≥ 2 but the slope is not above 0; - there are fewer than 100 cases, all coins together; - the cases fall on fewer than 30 distinct days.
