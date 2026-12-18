---
idea: 133-04_holdout-keeps-leading-falling-leaders
brief: 133_laggard-follows-or-stays-behind
data-instruments: LTC, NEAR, XMR, INJ, GRT, DOGE, ZEC, XRP, ADA, ALGO, BTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coins that fell most over the past 5 days fell far more than this coin -> replaced: no catalogue component computes the move of the coins that fell most; `CoinBehindLeadersComponent` reads only the third that rose most.
- Comparison: the coin's next 5-day return against the market's average return -> kept: the record's other coins' closes give the market's average return over 5 bars.
- Outcome: over the next 5 days the coin pulls further above the market average, more so the wider the gap -> kept: 5 bars on daily bars, graded by the gap.
- Verdict transfer: no: a test built on the rising leaders or the market average measures a different gap from the one this idea names.
Reason: The idea compares the coin with the third of the run's coins that fell most over 5 days. That data is in the coin's own data feeds (`other_coins`), and a regime rule plus a graded forecast could hold the idea. But no component computes it, alone or combined. `CoinBehindLeadersComponent` takes the rising third only, and `CoinAgainstMarketComponent` and `CoinRankAmongCoinsComponent` compare the coin with the average or with ranks, not with the biggest fallers.
