---
idea: 133-03_bottom-rank-in-rally-rises
brief: 133_laggards-catch-broad-market-moves
data-instruments: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the run's coins on average up over 3 days, this coin's 3-day return ranked near the bottom, graded by a lower rank and a larger share of coins up -> replaced: the catalogue gives an average of daily ranks (`CoinRankAmongCoinsComponent`) and an average of daily breadth (`CoinsMovingTogetherComponent`), not the rank of the 3-day return or the share of coins up over 3 days.
- Comparison: this coin's 3-day return against the other coins' 3-day returns -> replaced: by its one-day moves, each ranked, then averaged over 3 rows.
- Outcome: the coin rises over the next 5 days -> kept: long, horizon 5 bars on daily bars.
- Verdict transfer: no: a low average of daily ranks is not a 3-day return near the bottom, so neither a confirm nor a reject would carry over to the idea.
Reason: The coin's bars and the `other_coins` feed hold all the data, and the market's 3-day rise is `MarketMoveComponent` (period 3). No component ranks the coin's 3-day return among the other coins' 3-day returns. None counts the share of coins whose 3-day return is positive. Combining the averaged daily rank, breadth, `CoinAgainstMarketComponent` or `CoinBehindLeadersComponent` only measures other quantities: a gap in log return, or a mean of daily readings.
