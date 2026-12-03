---
idea: 096-03_range-top-rejection-decline
brief: 096_choppy-calm-upper-wick-fades
data-instruments: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in choppy calm markets, a day's high reaches the highest high of the past 30 days and its close falls back below it -> kept: the regime line covers choppy calm, but no component compares bar t's own high with the prior 30-day high.
- Comparison: upper shadow against the average daily range of the past 30 days -> kept: `UpperWickComponent` with `relative_to` "mean_range", `base_period` 30 and `exclude_current` 1.
- Outcome: the coin falls over the next 3 days, more for a longer shadow -> kept: a graded short held 3 bars.
- Verdict transfer: no: the situation that says when a position exists cannot be built, so no test of the idea can run.
Reason: The situation is a condition, so it must be a regime rule. It needs bar t's high at or above the highest high of bars t-30 to t-1. Every catalogue component that compares with a prior high uses the close, not the bar's high. These include `DistanceFromHighComponent`, `BreakoutInMeanRangesComponent`, `NarrowRangeBreakoutComponent`, `VolScaledBreakAboveHighComponent`, `FailedBreakoutDepthComponent` and `DonchianBreakoutComponent`. `RangeCompressionRatioComponent` (`exclude_current` 2) cannot tell a new high from a new low. Rules compare one component with a constant, so two components cannot be compared with each other.
