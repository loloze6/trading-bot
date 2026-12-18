---
idea: 133-01_broad-fall-coin-rebounds
brief: 133_broad-moves-revert-lone-moves-continue
data-instruments: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin fell over the last 3 days while most of the run's coins fell with it -> replaced: no component counts the share of coins with a 3-day fall; `CoinsMovingTogetherComponent` averages each day's risers minus fallers, which is a different quantity.
- Comparison: none (the rebound is graded by the depth of the 3-day fall and the share of coins that fell) -> adapted: graded inside the regime, with the share still missing as above.
- Outcome: the coin rebounds over the next 5 days -> kept: a long position held 5 bars on daily bars.
- Verdict transfer: no: with the share of coins that fell replaced by the average daily breadth, a result would not judge "most coins fell alongside it over 3 days".
Reason: The idea's situation needs the share of the run's coins whose close fell over the same 3 days. That is a regime condition (above one half) and also part of the grading. The other coins' closes are in the `other_coins` feed, and the config can hold such a rule. But no catalogue component, alone or combined, computes that share: `CoinsMovingTogetherComponent` averages one-bar breadth, and `MarketMoveComponent` and `CoinRankAmongCoinsComponent` measure the market's average move or a rank, not a count of 3-day fallers.
