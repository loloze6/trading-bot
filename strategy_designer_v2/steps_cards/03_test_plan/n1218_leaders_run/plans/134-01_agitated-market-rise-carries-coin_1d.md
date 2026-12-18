---
idea: 134-01_agitated-market-rise-carries-coin
brief: 134_agitated-market-broad-rally-carries
data-instruments: LTC, NEAR, XMR, INJ, GRT, DOGE, ZEC, XRP, ADA, ALGO, BTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in an agitated market, the other coins' average 5-day rise -> replaced: `MarketMoveComponent` also counts the traded coin's own move, and no component averages the other coins alone.
- Comparison: that rise measured against the coin's own usual 5-day swing over the past month -> replaced: no step divides one component by another, so `standardise` would scale the market move by its own past size instead.
- Outcome: the coin rises over the next 5 days, more as the scaled rise grows -> kept.
- Verdict transfer: no: a measure that mixes in the coin's own move and is not scaled by the coin's swing cannot confirm or reject a claim that the other coins' move, in the coin's swings, drives the coin.
Reason: Everything the idea needs is in the coin's own closes and the `other_coins` feed, and a single graded component could hold it. But no catalogue component gives the other coins' mean move without the traded coin. Combining `MarketMoveComponent` with `CoinAgainstMarketComponent` cannot remove the coin either, because each is standardised on its own scale. Nor can a config divide the market move by `MeanAbsReturnComponent` (the coin's usual 5-day move).
