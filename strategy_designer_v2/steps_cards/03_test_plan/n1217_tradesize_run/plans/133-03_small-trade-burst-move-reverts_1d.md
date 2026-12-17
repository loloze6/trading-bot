---
idea: 133-03_small-trade-burst-move-reverts
brief: 133_large-trades-persist-crowd-reverts
data-instruments: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 075cdd6762cb
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a day whose trade count jumps above its 30-day norm while average trade size falls below its norm -> replaced: the catalogue has a component for trade size against its norm, but none for trade count against its norm; volume would stand in for it.
- Comparison: the jump in trade count together with the drop in size, each against the coin's own 30-day norm, sizes the bet -> replaced: no component multiplies the joint strength into the direction of the move.
- Outcome: the day's one-day move is partly given back over the next 2 days -> kept: the negated one-day return, held 2 bars on daily bars.
- Verdict transfer: no: with trade count replaced by a volume proxy and the joint grading lost, neither result would speak for the idea.
Reason: The trade_count feed is in the coin's own data, but no component compares trade count with its 30-day norm. Combining `AverageTradeSizeComponent` with `VolumeRatioComponent` does not work either, because the config can only average components, not divide or multiply them. No component gives the signed one-day move graded by the count jump times the size drop, which the guide's weighted mean cannot build.
