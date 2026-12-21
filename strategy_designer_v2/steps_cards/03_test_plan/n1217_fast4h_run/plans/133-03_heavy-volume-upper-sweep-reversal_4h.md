---
idea: 133-03_heavy-volume-upper-sweep-reversal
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
- Situation: a 4h bar's high exceeds the previous 24 hours' highest high and the bar closes back below it -> kept: a regime rule on that bar (high above the prior 6-bar high, close below it), flat on every other bar.
- Comparison: that bar's volume against the coin's average 4h volume over the past 5 days -> kept: the bar's volume over the mean of the prior 30 bars, grading the short inside the regime.
- Outcome: price falls over the next 12 hours, more the heavier the volume -> adapted: "after the bar" becomes "on the bar", and the bet is held 3 bars (12 hours).
- Verdict transfer: yes: the config shorts exactly the sweep-and-reclaim bars, sized by that bar's relative volume, over the idea's 12-hour horizon.
Forecast: On each 4h bar the regime detector checks two things. HighAbovePriorHighComponent (period 6) must be above 0, so the bar's high is above the highest high of the 6 prior bars. DistanceFromHighComponent (period 6, source high, exclude_current 1) must be below 0, so the close is back below that prior high. Only such a bar is in `mean_reversion`; every other bar is flat. Inside that regime the forecast comes from VolumeRatioComponent (period 30, exclude_current 1): the bar's volume over the mean of the 30 prior bars. It is standardised (window 60, min_periods 20) and negated. So the forecast is always short on a sweep bar, near -10 at usual volume, and grows towards -20 as the bar's volume gets heavier against its 5-day average.
Config: 133-03_heavy-volume-upper-sweep-reversal_4h_config.json
Criterion:
- Horizon: 3 bars
- Main measure: The slope of the case's excess fall against the size of its forecast. A case is a sweep bar (regime `mean_reversion`, forecast < 0); on the same coin, a case is skipped if it falls within 3 bars of the previous kept case. Its excess fall is -(close[t+3]/close[t] - 1) minus the coin's normal 3-bar drift taken negative, so a larger value is a larger fall than usual. The slope is a least-squares fit of that excess fall on |forecast| (`post_pipeline_value` of sweep_volume), pooled over coins and windows; its t treats each day's cases as one piece of evidence.
- Supporting check: The mean excess fall over all cases is above 0. This judges the short against simply holding the coin.
- Confirm: The slope's t is 2 or more and the supporting check passes (mean excess fall > 0).
- Reject: The slope's t is -2 or less, meaning heavier-volume sweeps are followed by smaller falls.
- Inconclusive: A slope t between -2 and 2. Also a slope t of 2 or more with a mean excess fall at or below 0. At least 300 independent cases on at least 100 distinct days are needed; fewer is inconclusive.
