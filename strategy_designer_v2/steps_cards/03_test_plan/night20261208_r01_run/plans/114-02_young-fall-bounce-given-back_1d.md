---
idea: 114-02_young-fall-bounce-given-back
brief: 114_young-downtrend-keeps-sliding
data-instruments: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling market, a rise over the past 5 days, with few days since the falling state began -> replaced: no graded component weights the 5-day rise by the falling state's youth; the state's age exists only as a regime measure.
- Comparison: larger rise and younger falling state against smaller rise and older state -> replaced: the joint grading of rise and youth cannot be built, since components cannot be multiplied and an additive mix shorts young declines with no rise.
- Outcome: the coin falls over the next 10 days (10 bars), the bounce given back -> kept
- Verdict transfer: no: a test that drops the youth grading, or adds it on its own, tests a different idea.
Reason: The falling regime comes from the regime definition, and the 5-day rise is `PriceEvolutionComponent` (period 5) clipped at 0. The idea's youth grading is a different matter. "How many days since the falling state began" exists only in `MovingAverageAgeComponent`, which the catalogue marks as a regime measure and not a forecast source. No config step multiplies two components. A weighted sum would short young declines that had no bounce, which drops the idea's condition that a rise is being given back.
