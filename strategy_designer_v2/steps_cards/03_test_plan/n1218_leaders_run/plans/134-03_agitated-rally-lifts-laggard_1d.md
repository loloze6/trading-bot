---
idea: 134-03_agitated-rally-lifts-laggard
brief: 134_agitated-market-broad-rally-carries
data-instruments: LTC, NEAR, XMR, INJ, GRT, DOGE, ZEC, XRP, ADA, ALGO, BTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in an agitated market, the other coins have risen together over the past 5 days, their rise measured against the coin's own usual 5-day swing -> replaced: no component scales the other coins' 5-day rise by the coin's usual 5-day swing; `standardise` on `MarketMoveComponent` would scale it by the market's own past moves, and that market includes the coin.
- Comparison: the coin rose less than the other coins' average over those 5 days -> kept: `CoinAgainstMarketComponent` (period 5) is below 0 exactly when the coin trails the other coins' average, used as a regime rule.
- Outcome: the coin rises over the next 5 days, more the larger the scaled market rise -> kept: a long position held 5 bars, graded by the situation's strength.
- Verdict transfer: no: a config graded by the market's rise in its own usual moves tests a different strength than the market's rise in the coin's own swing, so its verdict would not transfer.
Reason: The idea grades the bet by the other coins' average 5-day rise divided by the traded coin's own usual 5-day swing. Both are in the coin's bars and the `other_coins` feed, but no component computes the ratio, and the config cannot divide one component by another. `MarketMoveComponent` also counts the traded coin in the market, and `standardise` scales it by its own past values, not by the coin's swing.
