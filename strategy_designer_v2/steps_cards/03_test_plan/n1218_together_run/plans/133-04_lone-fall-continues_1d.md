---
idea: 133-04_lone-fall-continues
brief: 133_broad-moves-revert-lone-moves-continue
data-instruments: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin has fallen over the last 3 days -> kept: its 3-day return below zero, a regime condition, graded by the depth of the fall.
- Comparison: the other coins of the run were split or mostly rose over those 3 days, and fewer falling with it means a larger effect -> replaced: the catalogue's breadth (`CoinsMovingTogetherComponent`) averages each day's rise-minus-fall count, which is not the share of coins whose 3-day return fell.
- Outcome: the coin keeps falling over the next 5 days -> kept: a short held for 5 bars on daily bars.
- Verdict transfer: no: a test on averaged daily breadth could confirm or reject a different idea, since three days where most coins rose each day can still leave most coins down over the 3 days.
Reason: The comparison needs the share of the run's other coins whose own 3-day return is negative. That data is in the coin's `other_coins` feed, but no component computes it. `CoinsMovingTogetherComponent` (daily counts averaged), `MarketMoveComponent` (mean log move), `CoinAgainstMarketComponent` and `CoinRankAmongCoinsComponent` each measure a different quantity, and no combination of them gives the share.
