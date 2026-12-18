---
idea: 133-02_laggard-catches-up-falling-leaders
brief: 133_laggard-follows-or-stays-behind
data-instruments: LTC, NEAR, XMR, INJ, GRT, DOGE, ZEC, XRP, ADA, ALGO, BTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coins that fell most over the past 5 days fell far more than this coin -> replaced: no component averages the bottom third of the other coins; `CoinBehindLeadersComponent` takes the top third (the biggest risers).
- Comparison: the coin's 5-day return against the average of those top fallers -> replaced: only the gap to the top risers or to the whole market can be computed.
- Outcome: the coin falls over the next 5 days, more so the wider the gap -> kept: a graded short held for 5 bars on 1d.
- Verdict transfer: no: a test against the risers or the market average would judge a different group from the fallers the idea names.
Reason: The idea needs the past 5-day move of the coins that fell most, and this coin's gap to it. That data is in the `other_coins` feed. But the catalogue's cross-coin components only give the top third by return (`CoinBehindLeadersComponent`), the market average (`MarketMoveComponent`, `CoinAgainstMarketComponent`) or a rank (`CoinRankAmongCoinsComponent`). No combination of them isolates the bottom third.
