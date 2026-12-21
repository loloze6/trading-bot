---
idea: 136-02_heavy-volume-breakout-continuation
brief: 136_breakout-volume-decides-follow-through
data-instruments: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 1a0820ac9efd
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a 4h bar closes above the prior 24h highest high on volume above its 5-day average -> adapted: both conditions form a regime on the breakout bar, and the holding period carries the "after".
- Comparison: the bar's volume against the coin's average 4h volume of the past 5 days -> kept: the bar's volume over the mean of the prior 30 bars, which also grades the position.
- Outcome: price rises over the next 12 hours, more the heavier the volume -> kept: a long held 3 bars, sized by volume above its average.
- Verdict transfer: yes: the book is long only on breakout bars with above-average volume, sized by the volume excess, and held for the idea's 12 hours.
Forecast: The forecast exists only on a bar whose close is above the highest high of the 6 prior bars and whose volume is above the mean volume of the 30 prior bars. The regime detector tests both conditions; every other bar is flat. Inside that regime the forecast is the bar's volume over its prior 30-bar mean, minus 1. It is standardised against its own past 60 values (target 10, cap 20) and clipped at 0, so the book is long only. The forecast is near 0 just above average volume and grows in proportion to how much heavier the bar is than usual.
Config: 136-02_heavy-volume-breakout-continuation_4h_config.json
Criterion:
- Horizon: 3 bars
- Main measure: On each case (a bet: the forecast rising by at least 2 points, read once per 3-bar grid cell), take the coin's 3-bar return from the signal bar's close minus the coin's mean 3-bar return over all its windows. Measure the mean of that excess return and its t, with cases on the same day summed as one.
- Supporting check: Split the cases at the median forecast. The mean excess 3-bar return of the upper half minus that of the lower half must be above 0.
- Confirm: The mean excess 3-bar return is positive with t ≥ 2, and the heavier half's mean excess return is above the lighter half's.
- Reject: The mean excess 3-bar return is negative with t ≤ -2.
- Inconclusive: Inconclusive if t is between -2 and 2, or if t ≥ 2 but the heavier half does not beat the lighter half. Also inconclusive with fewer than 100 cases, or fewer than 30 in either half.
