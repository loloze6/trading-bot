---
idea: 133-01_upper-sweep-reclaim-reversal
brief: 133_intraday-stop-sweep-reversal
data-instruments: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a 4h bar's high goes above the highest high of the previous 24 hours and the bar closes back below that high -> adapted: kept as a regime condition (high above the prior 6-bar high, close below it); inside the regime the forecast is graded by strength.
- Comparison: the highest high of the coin's previous 24 hours (6 bars, current bar excluded) -> kept
- Outcome: the price falls over the next 12 hours, more with a deeper pierce and a lower close -> kept: a short over 3 bars, sized by the pierce depth plus the close's depth below the level.
- Verdict transfer: yes: the test bets short only on sweep-and-reclaim bars, sized by the idea's two strengths, and it is judged on the 3-bar move that follows.
Forecast: The regime detector selects only the bars whose high is above the prior 6-bar highest high, measured by HighAbovePriorHighComponent with period 6 being above 0, and whose close is below that high, measured by DistanceFromHighComponent with period 6 on the highs, bar excluded, being below 0. Every other bar is flat. Inside the regime, two components each get equal weight: - The pierce: the percent by which the high exceeds the prior high, standardised, then negated. - The close back: the close's percent distance below the prior high, standardised, which is already negative. The forecast is their mean. It is always zero or negative, and the short grows continuously with the pierce depth and with how far below the level the bar closed. It nears 0 for a barely-pierced bar that closes just under the level.
Config: 133-01_upper-sweep-reclaim-reversal_4h_config.json
Criterion:
- Horizon: 3 bars
- Main measure: The cases are the short bets: a fall of the forecast of at least 2 points, read once per grid cell of 3 bars. For each case, take the coin's return over the next 3 bars minus its normal 3-bar drift, signed in the short direction (the unusual move). Measure its mean and its t, with each day's cases taken together.
- Supporting check: The mean unusual move of the cases whose absolute forecast is above the median must be at least that of the cases below the median.
- Confirm: The mean unusual move is positive with t ≥ 2 (the price falls more than its drift), and the supporting check passes.
- Reject: The mean unusual move is negative with t ≤ -2 (the price moves on in the sweep's direction).
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a confirming main measure whose supporting check fails. The test needs at least 100 cases on at least 50 distinct days; with fewer, it is inconclusive whatever the t.
