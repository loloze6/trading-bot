---
idea: 102-01_closeness-to-mean-in-swings
brief: 102_rising-agitated-average-pullback-bounce
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a rising, agitated market -> kept: the regime `rising agitated`, which code adds as vetoes.
- Comparison: the smaller the gap between the close and its 200-day mean, in 30-day usual daily swings, the larger the rise -> replaced: no catalogue component falls as that gap grows while staying positive and long-only without a constant offset, which is forbidden inside a regime.
- Outcome: a larger rise over the next 5 days, long -> kept: 5 bars on daily bars.
- Verdict transfer: no: the closeness grading cannot be built as stated, so neither result would transfer to the idea.
Reason: `MovingAverageDistanceComponent` (`period` 200, `base` "usual_moves", `vol_period` 30) gives the gap, but it grows with the gap and is positive inside a rising regime. Negating it gives a short; clipping the negation at 0 gives zero on every bar. Centring it needs the forbidden constant offset. No catalogue component gives a positive reading that grows as the close nears the 200-day mean.
