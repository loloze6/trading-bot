---
idea: 114-02_smooth-slide-keeps-falling
brief: 114_smooth-drift-continues-jumps-do-not
data-instruments: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's fall over the past 28 days, larger is stronger -> kept: the 28-bar return, short-side, graded by its size.
- Comparison: smoothness, the net 28-day loss as a share of the summed absolute daily moves -> replaced: the catalogue gives this efficiency ratio only as a regime measure, and no component multiplies it with the 28-day fall.
- Outcome: the coin keeps falling over the next 14 days, more for larger and smoother falls -> kept: a short held 14 bars.
- Verdict transfer: no: with no fall-times-smoothness forecast, a test could not tell smooth slides from jumpy falls of the same size.
Reason: The forecast must be the 28-day fall scaled by the 28-day efficiency ratio (net move over summed absolute daily moves), and no catalogue component gives that product. Raw ER(28) exists only as `EfficiencyRatioRegimeComponent`, a non-directional detector measure, and the config cannot multiply two components. Summing standardised `VolatilityScaledReturnComponent` and `ChoppinessWeightedScaledReversalComponent` cancels to return × ER only on a shared scale, which their separate standardisations break.
