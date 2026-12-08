---
idea: 114-01_smooth-rise-keeps-rising
brief: 114_smooth-drift-continues-jumps-do-not
data-instruments: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a rise over the past 28 days, and how smooth it was (net gain as a share of the summed daily moves) -> replaced: no component gives the 28-day rise weighted by its efficiency ratio; the nearest mix of two standardised components flips sign with their scales.
- Comparison: larger and smoother rises against smaller or jumpier ones -> adapted: graded, so the position grows with the rise times its smoothness.
- Outcome: the coin keeps rising over the next 14 days -> kept: each bet is held 14 daily bars.
- Verdict transfer: no: the forecast would not measure the rise weighted by its smoothness, so neither a confirm nor a reject would speak for the idea.
Reason: The forecast needs the 28-day return multiplied by the 28-day Kaufman efficiency ratio, and no config step multiplies two components. Adding a standardised `VolatilityScaledReturnComponent` to a standardised `ChoppinessWeightedScaledReversalComponent` would give return x ER only if both had the same scale. `standardise` gives each its own scale, so a choppy rise would turn into a short.
