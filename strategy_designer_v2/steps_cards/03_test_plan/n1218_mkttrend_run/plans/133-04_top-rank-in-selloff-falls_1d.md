---
idea: 133-04_top-rank-in-selloff-falls
brief: 133_laggards-catch-broad-market-moves
data-instruments: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: run's coins fell on average over 3 days, and this coin's 3-day return ranks near the top -> replaced: the catalogue only averages the coin's daily ranks, which is not the rank of its 3-day return.
- Comparison: the coin's rank among the run's coins, graded by the share of coins that fell -> replaced: the catalogue's breadth is a mean of daily up-minus-down shares, not the share of coins down over 3 days.
- Outcome: the coin falls over the next 5 days -> kept: a 5-bar horizon, short side.
- Verdict transfer: no: the forecast would rest on averaged daily ranks and daily breadth, not the 3-day rank and 3-day share the idea names.
Reason: The idea's data is in the coin's own bars and the `other_coins` feed. The config could hold it as a regime on `MarketMoveComponent` (period 3) below 0, with a graded short inside. But no component computes the rank of the coin's 3-day return among the run's coins, or the share of those coins whose 3-day return is negative. `CoinRankAmongCoinsComponent` and `CoinsMovingTogetherComponent` average one-bar readings over the period instead, and no weighting or combination of the existing components recovers a rank or a share of multi-bar returns.
