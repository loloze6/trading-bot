---
idea: 134-01_basket-momentum-lifts-every-coin
brief: 134_agitated-uptrend-market-push-carries
data-instruments: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising agitated market, the run's coins' average 20-day return against their swing over the same 20 days -> replaced: only the unscaled market move (`MarketMoveComponent`) exists, and no component divides it by the coins' 20-day swing.
- Comparison: whatever the coin's own 20-day return -> kept: the forecast reads only the market's move, never the coin's own.
- Outcome: the coin rises over the next 10 days, more the larger the scaled rise -> kept: 10 bars on daily bars, long.
- Verdict transfer: no: testing the unscaled market move would confirm or reject a different quantity, because a large raw rise in an agitated market can be a small one in swings.
Reason: The run's other coins are in the coins' own data feed (`other_coins`), and a regime plus one graded component could hold the idea. But no component divides the market's 20-day move by the coins' swing over the same 20 days. A config cannot divide one component by another. `standardise` scales by the move's own past size, not by the same window's swing, and `vol_normalize` uses the traded coin's 24-bar deviation alone.
