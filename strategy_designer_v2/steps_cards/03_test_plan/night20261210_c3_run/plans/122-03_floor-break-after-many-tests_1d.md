---
idea: 122-03_floor-break-after-many-tests
brief: 122_calm-uptrend-floor-break-slides
data-instruments: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, a daily close below the lowest low of the previous 20 days -> kept: the rising-calm regime is added by code, and the break is a detector rule on `DistanceFromHighComponent` (`extreme` "low", `source` "high", `exclude_current` 1, `period` 20) below 0.
- Comparison: a larger fall the more days in those 20 the low came close to the floor and the close ended back above it -> replaced: the only touch counter in the catalogue counts swing lows near a swing-low level, not days whose low neared the 20-day floor and closed above it.
- Outcome: the coin falls over the next 5 days -> kept: a short held 5 bars, judged against holding the coin.
- Verdict transfer: no: a test graded by swing-low clusters judges a different quantity, so it can neither confirm nor reject the claim about days that tested and held the floor.
Reason: The idea's strength is a count of past days whose low came within a band of the prior 20-day lowest low and whose close ended back above it. Nothing in the catalogue computes this. `SwingHighClusterCountComponent` (`pivot` "low") and `TouchWeightedSupportBreakDepthComponent` count strict swing lows around a swing-low level, which is a different quantity. They miss consecutive test days and lows at the window's edges, and the second also grows with the depth of the break, which the brief says does not matter. No composition of existing components gives a count of bars meeting a condition on low and close against a rolling floor.
