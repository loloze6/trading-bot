---
idea: 133-01_laggard-catches-up-rising-leaders
brief: 133_laggard-follows-or-stays-behind
data-instruments: LTC, NEAR, XMR, INJ, GRT, DOGE, ZEC, XRP, ADA, ALGO, BTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the top-rising coins rose over the past 5 days, far more than this coin -> replaced: no component gives the leaders' own 5-day move, so "leaders rose" cannot be a condition; only the gap is measured.
- Comparison: the coin's 5-day return against the leaders' 5-day return -> kept: `CoinBehindLeadersComponent` with period 5 gives the leaders' move minus the coin's move.
- Outcome: the coin rises over the next 5 days, more the wider the gap -> adapted: a long forecast graded by the gap, with each bet held 5 bars.
- Verdict transfer: no: without the leaders' rise as a condition, the test also takes falling markets, which belong to the brief's other side.
Reason: The idea holds a position only when the leaders rose, that is, when the leaders' 5-day move is above 0. That move equals the gap plus the coin's own 5-day log return. A regime rule compares one component's raw value with a threshold and cannot add two components. A `MarketMoveComponent` above 0 rule is stricter, because it leaves out times when the leaders rose but the market as a whole did not. A product in `score_product` mode is not a sum. No catalogue component outputs the leaders' move itself, although the `other_coins` feed holds every close it needs.
