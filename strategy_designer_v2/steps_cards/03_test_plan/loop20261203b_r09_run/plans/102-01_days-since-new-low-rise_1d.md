---
idea: 102-01_days-since-new-low-rise
brief: 102_falling-agitated-held-low-time-rises
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: days since the coin's low last set a new 30-day low, in a falling agitated market -> replaced: no catalogue component counts the bars since a new 30-day low; the regime itself is kept by code.
- Comparison: none (longer time without a new low, larger rise) -> kept
- Outcome: price rises over the next 5 days -> kept: a 5-bar horizon on 1d bars, long only.
- Verdict transfer: no: no component or combination measures the time since a new low, so a test of a substitute would not confirm or reject this idea.
Reason: The idea is graded by the number of days since the bar's low last fell below every low of the prior 30 days. No catalogue component, alone or combined, counts that time. `BarsSinceHighComponent` counts down from new closing highs, not lows. `DistanceFromHighComponent` with `extreme` "low" measures the distance from the low, which the brief says must not be the measure. The age components (`MovingAverageAgeComponent`, `RsiMidlineAgeComponent`) count runs on other quantities.
