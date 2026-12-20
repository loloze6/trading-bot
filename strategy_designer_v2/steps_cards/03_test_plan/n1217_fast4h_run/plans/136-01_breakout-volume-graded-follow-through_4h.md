---
idea: 136-01_breakout-volume-graded-follow-through
brief: 136_breakout-volume-decides-follow-through
data-instruments: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a 4h bar closes above the highest high of the prior 24 hours -> adapted: "after the bar" becomes "on the breakout bar". It is a regime rule: close above the highest high of bars t-6 to t-1 (DistanceFromHigh above 0), and the book is flat on every other bar.
- Comparison: that bar's volume against the mean 4h volume of the past 5 days -> kept: the bar's volume over the mean of the prior 30 bars, in log, graded.
- Outcome: over the next 12 hours the price falls after light breakouts and rises after heavy ones, more the further from usual -> kept: the signed position is held 3 bars.
- Verdict transfer: yes: on breakout bars only, the position's sign and size are the bar's volume against usual, so its 3-bar gains test exactly the claimed relation.
Forecast: The forecast is non-zero only on a breakout bar. That is a bar whose close is above the highest high of the 6 prior bars, read by DistanceFromHighComponent (period 6, source high, exclude_current 1) being above 0 in the regime detector. Every other bar is flat. On a breakout bar, the forecast is VolumeRatioComponent (period 30, exclude_current 1, form log): the log of the bar's volume over the mean volume of the 30 prior bars. It is standardised against its own past 60 values (min 20), which scales it without centring it. The result is positive (long) when the bar trades heavier than its 5-day mean and negative (short) when lighter. It is 0 at usual volume and grows in size the further the volume is from usual, capped at ±20.
Config: 136-01_breakout-volume-graded-follow-through_4h_config.json
Criterion:
- Horizon: 3 bars
- Main measure: Cases are the breakout bars (regime `trending`, forecast ≠ 0), keeping only the first case within any 3 bars of one coin-window. For each case, take the coin's 3-bar return from the bar's close minus the coin's mean 3-bar return (on non-overlapping stretches over all windows). Regress that excess return on the case's forecast (`post_pipeline_value` of `vol`), all coins pooled; the measure is the t of the slope.
- Supporting check: The heaviest third of cases by forecast must have a higher mean excess 3-bar return than the lightest third, with a Welch t of 2 or more.
- Confirm: The slope's t is 2 or more and the supporting check passes (heaviest third minus lightest third, Welch t ≥ 2).
- Reject: The slope's t is -2 or less: the move after a breakout falls as its volume grows.
- Inconclusive: A slope t between -2 and 2, or a slope t of 2 or more without the supporting check passing. At least 100 independent cases are needed, else inconclusive.
