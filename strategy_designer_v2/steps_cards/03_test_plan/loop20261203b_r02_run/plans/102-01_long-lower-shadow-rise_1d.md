---
idea: 102-01_long-lower-shadow-rise
brief: 102_choppy-calm-lower-wick-rises
data-instruments: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, a day with a long lower shadow, min(open, close) minus low -> replaced: no catalogue component gives this shadow against a mean range, only close minus low or the shadow over the day's own range or close.
- Comparison: the shadow against the coin's average daily range over the past 20 days -> replaced: `standardise` would judge the shadow against its own past size, not against the 20-day mean bar range.
- Outcome: a rise over the next 3 days, larger after a longer shadow -> kept: a graded long position held 3 bars.
- Verdict transfer: no: the test would measure a different quantity than the shadow in 20-day mean ranges, so its verdict would not carry to the idea.
Reason: The idea needs the lower shadow, min(open, close) minus low, measured in the coin's 20-day mean daily range. `LowerWickComponent` offers only "range" or "close" as the base. The nearest components (`BreakoutInMeanRangesComponent` with `extreme` "low", `VolatilityScaledDistanceFromHighComponent`) measure close minus low, which counts an up day's body as shadow. The config cannot multiply or divide two components, so no combination gives the ratio.
