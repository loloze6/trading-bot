---
idea: 134-02_agitated-broad-rise-carries-coin
brief: 134_agitated-market-broad-rally-carries
data-instruments: LTC, NEAR, XMR, INJ, GRT, DOGE, ZEC, XRP, ADA, ALGO, BTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in an agitated market, the share of the other coins that rose over the past 5 days -> replaced: the only catalogue breadth measure, `CoinsMovingTogetherComponent`, averages daily up-minus-down counts and includes the traded coin, so it does not count the other coins whose 5-day return was positive.
- Comparison: none (the idea is a graded relation: the larger the share, the larger the rise) -> kept
- Outcome: the coin rises over the next 5 days, more as the share grows -> kept: 5 bars, long when the share is high.
- Verdict transfer: no: a test on daily breadth that includes the coin itself could confirm or reject an effect of the coin's own moves, not of the share of other coins that rose over 5 days.
Reason: The other coins' closes are in the `other_coins` feed, and a graded share would fit the config's logic. No catalogue component, alone or combined, counts the share of the other coins whose 5-bar return was positive. `CoinsMovingTogetherComponent` measures daily breadth and counts the traded coin, `MarketMoveComponent` measures the average size of the move, and `CoinRankAmongCoinsComponent` ranks the coin against the others.
