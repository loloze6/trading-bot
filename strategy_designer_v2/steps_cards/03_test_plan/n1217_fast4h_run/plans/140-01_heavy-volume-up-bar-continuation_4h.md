---
idea: 140-01_heavy-volume-up-bar-continuation
brief: 140_heavy-volume-4h-up-bar-carries
data-instruments: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 1a0820ac9efd
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a rising 4h bar on volume heavy against the coin's average -> adapted: "heavy" is a regime condition (volume ratio ≥ 1.5, convention), and the position is graded by the volume ratio inside it.
- Comparison: the bar's volume against the coin's average 4h volume of the past 5 days -> kept: the 30 prior bars, with the current bar excluded.
- Outcome: a further rise over the next 24 hours, larger with heavier volume -> kept: a 6-bar horizon, judged against the coin's normal drift.
- Verdict transfer: yes: the config holds long only on heavy-volume rising bars, sized by the volume ratio, for 24 hours, so its gains test both claims directly.
Forecast: The book is long only on a bar that closed above the previous close and whose volume is at least 1.5 times the mean volume of the prior 30 bars (5 days). It is flat on every other bar. Inside that situation, the forecast is the log of the bar's volume over that 30-bar mean. It is standardised against its own last 60 values, so it rises continuously as the volume gets heavier: about 10 at a usual-sized log ratio, up to the cap of 20. The ratio is at least 1.5 inside the regime, so the forecast is always positive and never short.
Config: 140-01_heavy-volume-up-bar-continuation_4h_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 6 bars
- Main measure: Each case is a signal bar: a rise of the forecast of at least 2 points, read once per 6-bar grid cell. For each case, take the coin's return from that bar's close over the next 6 bars, minus the coin's mean 6-bar return over all windows (holding the coin). The measure is the mean of this excess return, with its t computed with the cases of one day taken together, before costs.
- Supporting check: Across the cases, regress the excess 6-bar return on the component's raw log volume ratio (`last_history_value`). The check passes if the slope has t ≥ 2.
- Confirm: The mean excess 6-bar return is positive with t ≥ 2 and the volume slope has t ≥ 2.
- Reject: The mean excess 6-bar return has t ≤ -2, or the volume slope has t ≤ -2.
- Inconclusive: Every other result is inconclusive. That includes a main t between -2 and 2, and a main t ≥ 2 with a slope t between -2 and 2. The test needs at least 100 distinct days with cases, across all coins and windows, or it is inconclusive whatever the t.
