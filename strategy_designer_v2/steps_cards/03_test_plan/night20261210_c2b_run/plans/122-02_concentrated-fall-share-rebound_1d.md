---
idea: 122-02_concentrated-fall-share-rebound
brief: 122_young-sharp-fall-rebound-only
data-instruments: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, the share of the coin's current leg down that came in its last 3 days -> replaced: the regime is kept, but no component measures the share of the leg; the nearest ones measure the largest losses' share, the down streak or a product of two falls.
- Comparison: the larger the share against a smaller share -> kept: a graded forecast that grows with the share.
- Outcome: the coin rises over the next 5 days -> kept: long only, horizon 5 daily bars.
- Verdict transfer: no: a test built from the nearest components would measure a different quantity than the recent share of the leg down.
Reason: Every input is in the coin's own closes, and a graded one-sided component fits the config, inside the regime the code adds. But no catalogue component, alone or combined, gives the last 3 days' fall as a share of the current leg down. The config cannot divide one component by another. `TopLossesShareOfFallComponent` and `LossShareBeyondLargestComponent` measure the largest losses, not the latest days. `DownStreakLossInUsualMovesComponent` and `FallTimesFallComponent` measure size, not share.
