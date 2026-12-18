---
idea: 133-02_broad-rise-coin-pulls-back
brief: 133_broad-moves-revert-lone-moves-continue
data-instruments: LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin rose over the last 3 days while most of the run's coins rose with it -> replaced: by the 3-day mean of daily breadth (`CoinsMovingTogetherComponent`), not the share of coins up over the 3 days.
- Comparison: none -> kept
- Outcome: the coin falls back over the next 5 days, more the bigger its rise and the share of coins that rose -> kept
- Verdict transfer: no: daily breadth averaged over 3 bars is a different quantity from the share of coins whose 3-day move was up, so neither verdict transfers.
Reason: The idea's situation is the share of the run's coins whose own 3-day move was up, and it needs only the run's other-coins feed. But the catalogue's cross-coin components give the mean daily breadth (`CoinsMovingTogetherComponent`), the average move (`MarketMoveComponent`), the coin's rank, or its gap to the leaders, and none of these, alone or combined, counts the coins that rose over 3 days.
