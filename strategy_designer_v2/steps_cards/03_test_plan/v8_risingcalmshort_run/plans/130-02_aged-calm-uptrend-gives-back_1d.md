---
idea: 130-02_aged-calm-uptrend-gives-back
brief: 130_young-calm-uptrend-drift-premium
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 2f0d204ad899
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a rising calm market (close above its 200-day mean, 90-day swing under its past year's median) -> kept: the header's `rising calm` regime, added by step 3's code.
- Comparison: the more days the coin has spent in that joint state -> replaced: no catalogue component gives the joint age, so it could only be the age of one element or a mean of the two ages.
- Outcome: a larger fall over the next 20 days -> kept: a short forecast held 20 bars, graded by the age.
- Verdict transfer: no: a test graded by one element's age, or by the mean of the two ages, does not judge the joint age that the idea names.
Reason: The idea's strength is the time since the coin entered the joint state. That time is the smaller of two run lengths: the bars the close has held above its 200-day SMA, and the bars the 90-day swing has held under its past year's median. Both come from the coin's own closes. A weighted mean of `MovingAverageAgeComponent` and `VolatilityMedianAgeComponent` cannot take a minimum. The catalogue has only the mirror case, `BelowAverageAgitatedAgeComponent` (below the average, agitated), and has no above-average, calm version.
