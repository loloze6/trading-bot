---
idea: 110-01_old-peak-breakout-age-graded
brief: 110_rising-calm-old-peak-clearance
data-instruments: BTC, ALGO, ZEC, CRV, FIL, DOGE, LTC, LDO, GRT, BCH, XRP, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, a close above the coin's highest earlier close -> adapted: rising calm is the header regime that code adds, and the event is a component that is zero except on a clearing close, held 20 bars.
- Comparison: the more days the cleared peak stood unbroken, the larger the rise -> replaced: no component gives the age of the cleared peak; Donchian or breakout windows measure how much history was cleared, not how long the peak stood.
- Outcome: keeps rising over the next 20 days -> kept: horizon of 20 bars on daily bars, long only.
- Verdict transfer: no: grading by the depth of history cleared would confirm or reject a different claim than "older peaks give larger rises".
Reason: The idea's strength is the age of the cleared peak: how many bars the highest prior close stood unbroken before this close cleared it. The bars hold this, but no catalogue component computes it, and no combination can. The config cannot lag a value or take a maximum over a lagged window, and `BarsSinceHighComponent` already reads its maximum on the breakout bar itself.
